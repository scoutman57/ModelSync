from contextlib import redirect_stderr, redirect_stdout
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError

from modelsync.catalog import CatalogError, replace_catalog
from modelsync.cli import main


def managed(slug, cloud=False, **fields):
    provider = "Ollama Cloud" if cloud else "Ollama"
    return {
        "slug": slug,
        "display_name": f"{provider} — {slug}",
        "description": f"{provider} model",
        "visibility": "list",
        **fields,
    }


class ModelSyncTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.catalog = self.root / "test-models.json"
        self.native = {
            "slug": "native",
            "display_name": "OpenAI native",
            "visibility": "hide",
            "custom": {"value": [1, 2]},
        }
        self.write_catalog(self.native)

    def write_catalog(self, *models):
        self.catalog.write_text(json.dumps({"extra": {"keep": True}, "models": models}))

    def read_models(self):
        return json.loads(self.catalog.read_bytes())["models"]

    def backup_paths(self):
        return sorted(self.root.glob("test-models.json.backup.*"))

    def run_cli(self, *args, catalog_first=True):
        stdout, stderr = StringIO(), StringIO()
        options = ["--catalog", str(self.catalog), "--ollama-url", "127.0.0.1:11434"]
        argv = options + list(args) if catalog_first else list(args) + options
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def mock_api(self, tags, show):
        def respond(request, timeout):
            self.assertEqual(timeout, 15)
            self.assertTrue(request.full_url.startswith("http://127.0.0.1:11434/api/"))
            if request.full_url.endswith("/api/tags"):
                self.assertEqual(request.get_method(), "GET")
                payload = {"models": tags}
            else:
                self.assertTrue(request.full_url.endswith("/api/show"))
                self.assertEqual(request.get_method(), "POST")
                payload = show[json.loads(request.data)["model"]]
            if isinstance(payload, Exception):
                raise payload
            return BytesIO(json.dumps(payload).encode())

        mock = patch("modelsync.ollama.urlopen", side_effect=respond)
        self.addCleanup(mock.stop)
        return mock.start()

    def test_sync_migrates_and_reconciles_models_idempotently(self):
        starter = managed("qwen3-coder:30b", shell_type="unified_exec", custom=[42])
        self.write_catalog(
            self.native, starter, starter.copy(), managed("stale"), managed("embed"),
            managed("native"),
        )
        original = self.catalog.read_bytes()
        api = self.mock_api(
            [
                {"name": "native"}, {"name": "local"}, {"model": "local"},
                {"name": "qwen3-coder:30b"}, {"name": "embed"},
                {"name": "remote", "remote_host": "https://example.com"},
                {"name": "foo:70b-cloud"}, {"name": "foo:cloud"},
            ],
            {
                "local": {
                    "capabilities": ["completion", "vision", "tools"],
                    "model_info": {
                        "general.architecture": "local",
                        "local.context_length": 48000,
                        "other.context_length": 80000,
                    },
                },
                "qwen3-coder:30b": {
                    "capabilities": ["completion"],
                    "model_info": {"qwen.context_length": 8192, "other.context_length": True},
                },
                "embed": {"capabilities": ["embedding"]},
                "remote": {"capabilities": ["completion"]},
                "foo:70b-cloud": {"capabilities": ["completion"]},
                "foo:cloud": {"capabilities": ["completion"]},
            },
        )

        code, output, error = self.run_cli("--max-context", "64000")
        self.assertEqual((code, error), (0, ""))
        self.assertIn("Removed: 4", output)
        self.assertIn("Skipped: 2", output)
        self.assertEqual(api.call_count, 7)
        models = self.read_models()
        self.assertEqual(models[0], self.native)
        entries = {model["slug"]: model for model in models}
        self.assertEqual(len(entries), len(models))
        self.assertNotIn("embed", entries)
        self.assertNotIn("stale", entries)
        self.assertEqual(entries["local"]["input_modalities"], ["text", "image"])
        self.assertTrue(entries["local"]["supports_search_tool"])
        self.assertFalse(entries["local"]["supports_parallel_tool_calls"])
        self.assertEqual(entries["local"]["context_window"], 48000)
        self.assertEqual(entries["local"]["custom"], [42])
        self.assertEqual(entries["qwen3-coder:30b"]["max_context_window"], 8192)
        for name in ("remote", "foo:70b-cloud", "foo:cloud"):
            self.assertEqual(entries[name]["display_name"], f"Ollama Cloud — {name}")
        self.assertEqual(entries["remote"]["context_window"], 32768)
        self.assertEqual(json.loads(self.catalog.read_bytes())["extra"], {"keep": True})
        self.assertEqual(self.backup_paths()[0].read_bytes(), original)
        self.assertEqual(self.catalog.stat().st_mode & 0o777, 0o600)

        inode = self.catalog.stat().st_ino
        code, output, error = self.run_cli("sync", "--max-context", "64000")
        self.assertEqual((code, error), (0, ""))
        self.assertIn("Catalog is up to date.", output)
        self.assertEqual(len(self.backup_paths()), 1)
        self.assertEqual(self.catalog.stat().st_ino, inode)

    def test_dry_run_previews_changes_and_fresh_sync_uses_context_cap(self):
        original = self.catalog.read_bytes()
        self.mock_api(
            [{"name": "new"}],
            {"new": {"capabilities": ["completion"], "model_info": {"a.context_length": 16384}}},
        )
        code, output, error = self.run_cli(
            "sync", "--dry-run", "--max-context", "4096", catalog_first=False
        )
        self.assertEqual((code, error), (0, ""))
        self.assertIn("ADDED: new", output)
        self.assertEqual(self.catalog.read_bytes(), original)
        self.assertFalse(self.backup_paths())

        with patch.dict(os.environ, {"MODELSYNC_MAX_CONTEXT": "4096"}):
            self.assertEqual(self.run_cli("sync")[0], 0)
        model = self.read_models()[1]
        self.assertEqual(model["display_name"], "Ollama — new")
        self.assertEqual(model["context_window"], 4096)
        self.assertEqual(model["shell_type"], "unified_exec")
        self.assertFalse(model["supports_search_tool"])

    def test_show_failure_preserves_installed_entry_while_removing_stale(self):
        existing = managed("existing", context_window=10000)
        self.write_catalog(self.native, existing, managed("gone"))
        self.mock_api([{"model": "existing"}], {"existing": URLError("offline")})
        code, output, error = self.run_cli("sync")
        self.assertEqual((code, error), (0, ""))
        self.assertIn("SKIPPED: existing", output)
        self.assertEqual(self.read_models(), [self.native, existing])

    def test_unavailable_ollama_leaves_catalog_untouched(self):
        self.write_catalog(self.native, managed("old"))
        original = self.catalog.read_bytes()
        with patch("modelsync.ollama.urlopen", side_effect=URLError("connection refused")):
            code, output, error = self.run_cli("sync")
            self.assertEqual(code, 1)
            self.assertIn("connection refused", error)
            self.assertNotIn("Traceback", error)
            code, output, error = self.run_cli("doctor")
        self.assertEqual(code, 1)
        self.assertIn("Catalog: OK", output)
        self.assertIn("connection refused", error)
        self.assertEqual(self.catalog.read_bytes(), original)
        self.assertFalse(self.backup_paths())

    def test_invalid_inventory_cannot_remove_models_but_empty_inventory_can(self):
        self.write_catalog(self.native, managed("old"))
        original = self.catalog.read_bytes()
        with patch("modelsync.ollama.urlopen", return_value=BytesIO(b'{"models": [{}]}')):
            self.assertEqual(self.run_cli("sync")[0], 1)
        self.assertEqual(self.catalog.read_bytes(), original)
        self.assertFalse(self.backup_paths())

        self.mock_api([], {})
        self.assertEqual(self.run_cli("sync")[0], 0)
        self.assertEqual(self.read_models(), [self.native])

    def test_backups_list_and_purge_keep_latest_three_and_ignore_symlinks(self):
        for number in range(5):
            backup = self.catalog.with_name(f"{self.catalog.name}.backup.legacy-{number}")
            backup.write_bytes(b"backup")
            os.utime(backup, (number, number))
        linked = self.catalog.with_name(f"{self.catalog.name}.backup.link")
        linked.symlink_to(self.catalog)
        directory = self.catalog.with_name(f"{self.catalog.name}.backup.dir")
        directory.mkdir()
        code, output, error = self.run_cli("backups")
        self.assertEqual((code, error), (0, ""))
        self.assertLess(output.index("legacy-4"), output.index("legacy-0"))
        self.assertNotIn(".backup.link", output)
        self.assertNotIn(".backup.dir", output)

        self.assertIn("Backups to remove:  2", self.run_cli("--dry-run", "purge")[1])
        oldest = [
            self.catalog.with_name(f"{self.catalog.name}.backup.legacy-{number}")
            for number in range(2)
        ]
        self.assertTrue(all(path.is_file() for path in oldest))
        self.assertIn("Backups retained: 3", self.run_cli("purge")[1])
        self.assertFalse(any(path.exists() for path in oldest))
        self.assertTrue(linked.is_symlink())
        self.assertTrue(directory.is_dir())
        self.assertIn("Backups removed:  3", self.run_cli("purge", "--retain", "0")[1])
        self.assertEqual(self.read_models(), [self.native])

    def test_restore_validates_backup_and_snapshots_previous_catalog(self):
        previous = self.catalog.read_bytes()
        source = self.catalog.with_name(f"{self.catalog.name}.backup.sample")
        restored = b'{"models":[{"slug":"older","visibility":"list"}]}\n'
        source.write_bytes(restored)
        self.assertIn("Would restore", self.run_cli("restore", "--dry-run")[1])
        self.assertEqual(self.catalog.read_bytes(), previous)
        self.assertEqual(self.run_cli("restore", "../sample")[0], 1)
        self.assertEqual(self.run_cli("restore", source.name)[0], 0)
        self.assertEqual(self.catalog.read_bytes(), restored)
        self.assertIn(previous, [backup.read_bytes() for backup in self.backup_paths()])
        self.assertEqual(len(self.backup_paths()), 2)
        self.assertIn("already matches", self.run_cli("restore", source.name)[1])
        self.assertEqual(len(self.backup_paths()), 2)
        self.catalog.unlink()
        self.assertEqual(self.run_cli("restore", source.name)[0], 0)
        self.assertEqual(self.catalog.read_bytes(), restored)
        self.assertEqual(len(self.backup_paths()), 2)
        self.catalog.write_bytes(b"damaged")
        self.assertEqual(self.run_cli("restore", source.name)[0], 0)
        self.assertEqual(self.catalog.read_bytes(), restored)
        damaged = next(path for path in self.backup_paths() if path.read_bytes() == b"damaged")
        self.assertEqual(self.run_cli("restore", damaged.name)[0], 1)

    def test_replace_rejects_changed_catalog_and_cleans_up_after_failed_write(self):
        before = self.catalog.read_bytes()
        after = b'{"models":[]}'
        self.catalog.write_bytes(after)
        with self.assertRaisesRegex(CatalogError, "changed during"):
            replace_catalog(self.catalog, before, after, self.fail)
        self.assertFalse(self.backup_paths())
        self.assertEqual(list(self.root.iterdir()), [self.catalog])

        self.mock_api([{"name": "new"}], {"new": {"capabilities": ["completion"]}})
        with patch("modelsync.catalog.os.replace", side_effect=PermissionError("denied")):
            self.assertEqual(self.run_cli("sync")[0], 1)
        self.assertEqual(self.catalog.read_bytes(), after)
        self.assertEqual(list(self.root.iterdir()), [self.catalog])

    def test_reporting_and_help(self):
        self.write_catalog(self.native, managed("local"), managed("cloud:cloud", cloud=True))
        self.assertEqual(self.run_cli("list")[1].splitlines(), [
            "Ollama — local", "Ollama Cloud — cloud:cloud",
        ])
        status = json.loads(self.run_cli("status")[1])
        self.assertEqual(status, {
            "total": 3, "visible": 2, "hidden": 1, "ollama": 2, "openai": 1,
            "ollama_local": 1, "ollama_cloud": 1,
        })
        self.mock_api([], {})
        code, output, error = self.run_cli("doctor")
        self.assertEqual((code, error), (0, ""))
        self.assertIn("Ollama: OK", output)
        self.assertIn("ModelSync 0.1.0", self.run_cli("version")[1])
        self.assertIn("--retain", self.run_cli("help", "purge")[1])

    def test_environment_catalog_and_protected_neighbor_files(self):
        path = self.root / "ollama-launch-models.json"
        self.catalog.rename(path)
        neighbors = ["auth.json", "config.toml", "models_cache.json"]
        for name in neighbors:
            (self.root / name).write_text(name)
        self.mock_api([{"name": "new"}], {"new": {"capabilities": ["completion"]}})
        with patch.dict(os.environ, {"CODEX_HOME": str(self.root), "MODELSYNC_CATALOG": ""}):
            with redirect_stdout(StringIO()):
                self.assertEqual(main(["--ollama-url", "127.0.0.1:11434"]), 0)
        self.assertIn("Ollama — new", path.read_text())
        for name in neighbors:
            self.assertEqual((self.root / name).read_text(), name)


if __name__ == "__main__":
    unittest.main()
