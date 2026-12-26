"""Plan catalog updates and replace catalog files atomically."""

from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass, field
import fcntl
import json
import os
from pathlib import Path
import tempfile

from .ollama import OllamaError

OLLAMA_PROVIDERS = ("Ollama", "Ollama Cloud")
PREFERRED_TEMPLATE = "qwen3-coder:30b"


class CatalogError(RuntimeError):
    """The catalog could not safely be read or changed."""


def read_catalog_bytes(path):
    if path.is_symlink() or not path.is_file():
        raise CatalogError(f"Expected a regular catalog file at {path}")
    return path.read_bytes()


def decode_catalog(raw, path):
    try:
        catalog = json.loads(raw)
    except (UnicodeError, ValueError) as exc:
        raise CatalogError(f"Invalid catalog JSON in {path}: {exc}") from exc
    models = catalog.get("models") if isinstance(catalog, dict) else None
    if not isinstance(models, list) or any(
        not isinstance(model, dict)
        or not isinstance(model.get("slug"), str)
        or not model["slug"].strip()
        for model in models
    ):
        raise CatalogError(f"Expected a models list with nonempty slugs in {path}")
    return catalog


def read_catalog(path):
    raw = read_catalog_bytes(path)
    return raw, decode_catalog(raw, path)


def provider(model):
    """Recognize the exact display and description written by the legacy script."""
    for name in OLLAMA_PROVIDERS:
        if (
            model.get("display_name") == f"{name} — {model['slug']}"
            and model.get("description") == f"{name} model"
        ):
            return name
    return None


@dataclass
class Changes:
    added: list = field(default_factory=list)
    updated: list = field(default_factory=list)
    removed: list = field(default_factory=list)
    skipped: list = field(default_factory=list)

    @property
    def changed(self):
        return bool(self.added or self.updated or self.removed)


def plan_sync(catalog, client, max_context):
    installed = client.installed()
    changes = Changes()
    models = catalog["models"]
    native_slugs = {model["slug"] for model in models if not provider(model)}
    managed = {}
    for model in models:
        if provider(model):
            managed.setdefault(model["slug"], model)
    template = managed.get(PREFERRED_TEMPLATE, next(iter(managed.values()), {}))

    replacements = {}
    for rank, name in enumerate(sorted(installed)):
        if name in native_slugs:
            changes.skipped.append((name, "Conflicts with a native catalog entry"))
            continue
        try:
            info = client.show(name, max_context, remote=installed[name])
        except OllamaError as exc:
            changes.skipped.append((name, str(exc)))
            if name in managed:
                replacements[name] = managed[name]
            continue
        if "completion" not in info.capabilities:
            changes.skipped.append((name, "Not a completion model"))
            continue
        previous = managed.get(name)
        entry = _entry(name, info, previous if previous is not None else template, rank)
        replacements[name] = entry
        if previous is None:
            changes.added.append(name)
        elif entry != previous:
            changes.updated.append(name)

    result = []
    for model in models:
        name = model["slug"]
        if not provider(model):
            result.append(model)
        elif name in replacements:
            result.append(replacements.pop(name))
        else:
            changes.removed.append(name)
    result.extend(replacements.values())
    return {**catalog, "models": result}, changes


def _entry(name, info, template, rank):
    provider_name = "Ollama Cloud" if info.cloud else "Ollama"
    entry = deepcopy(template) if template else _default_entry()
    entry.update(
        slug=name,
        display_name=f"{provider_name} — {name}",
        description=f"{provider_name} model",
        visibility="list",
        context_window=info.context_window,
        max_context_window=info.context_window,
        input_modalities=["text", "image"] if "vision" in info.capabilities else ["text"],
        supports_parallel_tool_calls=False,
        supports_search_tool="tools" in info.capabilities,
        supported_reasoning_levels=[],
        default_reasoning_level=None,
        priority=-10 - rank,
    )
    return entry


def _default_entry():
    return {
        "additional_speed_tiers": [],
        "apply_patch_tool_type": None,
        "auto_compact_token_limit": None,
        "availability_nux": None,
        "base_instructions": "You are Codex, a coding agent collaborating in a shared workspace.",
        "default_reasoning_summary": "auto",
        "default_service_tier": None,
        "default_verbosity": None,
        "effective_context_window_percent": 95,
        "experimental_supported_tools": [],
        "include_apps_usage_instructions": True,
        "include_plugin_usage_instructions": True,
        "include_skills_usage_instructions": True,
        "model_messages": None,
        "service_tiers": [],
        "shell_type": "unified_exec",
        "support_verbosity": False,
        "supported_in_api": True,
        "supports_image_detail_original": False,
        "supports_reasoning_summaries": False,
        "supports_reasoning_summary_parameter": False,
        "truncation_policy": {"mode": "bytes", "limit": 10000},
        "upgrade": None,
        "web_search_tool_type": "text",
    }


@contextmanager
def catalog_lock(path):
    # Lock the directory so replacing the catalog inode does not release the lock.
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        yield
    finally:
        os.close(directory)


def encode_catalog(catalog):
    return (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def replace_catalog(path, before, after, save_backup):
    """Commit a changed catalog and return the backup path."""
    if before == after:
        return None

    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=f".{path.name}.", suffix=".tmp", delete=False
        ) as output:
            temporary = Path(output.name)
            output.write(after)
            output.flush()
            os.fsync(output.fileno())
        current = read_catalog_bytes(path) if path.exists() or path.is_symlink() else None
        if current != before:
            raise CatalogError("Catalog changed during the operation. Run the command again.")
        backup = save_backup(path, before) if before is not None else None
        try:
            os.replace(temporary, path)
        except OSError:
            if backup is not None:
                backup.unlink()
            raise
        return backup
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
