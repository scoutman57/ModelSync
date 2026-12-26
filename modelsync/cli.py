"""The model-sync command-line interface."""

import argparse
from collections import Counter
from contextlib import nullcontext
from datetime import datetime
import json
import sys

from . import __version__
from .backups import create_backup, list_backups, select_backup
from .catalog import (
    CatalogError,
    catalog_lock,
    decode_catalog,
    encode_catalog,
    plan_sync,
    provider,
    read_catalog,
    read_catalog_bytes,
    replace_catalog,
)
from .config import Config, DEFAULT_RETAIN
from .ollama import OllamaClient, OllamaError

COMMANDS = {
    "sync": "Synchronize Ollama models (default)",
    "purge": "Remove old catalog backups",
    "backups": "List catalog backups newest first",
    "list": "List visible models",
    "status": "Show model catalog statistics as JSON",
    "doctor": "Check access to the catalog and Ollama",
    "restore": "Restore a catalog backup (default: newest)",
    "version": "Show the ModelSync version",
    "help": "Show help for ModelSync or a command",
}


def _nonnegative(text):
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError("expected an integer") from None
    if value < 0:
        raise argparse.ArgumentTypeError("expected a nonnegative integer")
    return value


def _positive(text):
    value = _nonnegative(text)
    if value == 0:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return value


def _parsers():
    options = argparse.ArgumentParser(add_help=False, argument_default=argparse.SUPPRESS)
    options.add_argument("--catalog", metavar="PATH", help="override catalog path")
    options.add_argument("--ollama-url", metavar="URL", help="override Ollama server URL")
    options.add_argument(
        "--max-context", type=_positive, metavar="TOKENS", help="cap Ollama context windows"
    )
    options.add_argument("--dry-run", action="store_true", help="preview changes without writing")

    parser = argparse.ArgumentParser(
        prog="model-sync",
        description="Synchronize local and cloud Ollama models with the Codex launcher catalog.",
        parents=[options],
    )
    parser.add_argument("--version", action="version", version=f"ModelSync {__version__}")
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")
    commands = {
        name: subparsers.add_parser(name, help=help_text, description=help_text, parents=[options])
        for name, help_text in COMMANDS.items()
    }
    commands["purge"].add_argument(
        "--retain", type=_nonnegative, default=DEFAULT_RETAIN,
        metavar="COUNT", help=f"backups to retain (default: {DEFAULT_RETAIN})",
    )
    commands["restore"].add_argument("backup", nargs="?", help="filename from model-sync backups")
    commands["help"].add_argument("topic", nargs="?", choices=COMMANDS)
    return parser, commands


def main(argv=None):
    parser, commands = _parsers()
    args = parser.parse_args(argv)
    command = args.command or "sync"
    if command == "help":
        (commands[args.topic] if args.topic else parser).print_help()
        return 0
    if command == "version":
        print(f"ModelSync {__version__}")
        return 0

    try:
        config = Config.from_options(
            getattr(args, "catalog", None),
            getattr(args, "ollama_url", None),
            getattr(args, "max_context", None),
            use_ollama=command in {"sync", "doctor"},
        )
        dry_run = getattr(args, "dry_run", False)
        path = config.catalog
        if command == "sync":
            _sync(config, dry_run)
        elif command == "purge":
            _purge(path, args.retain, dry_run)
        elif command == "backups":
            _backups(path)
        elif command == "list":
            for model in read_catalog(path)[1]["models"]:
                if model.get("visibility") == "list":
                    print(model.get("display_name", model["slug"]))
        elif command == "status":
            _status(path)
        elif command == "doctor":
            return _doctor(config)
        elif command == "restore":
            _restore(path, args.backup, dry_run)
    except (CatalogError, OllamaError, OSError, ValueError) as exc:
        print(f"model-sync: {exc}", file=sys.stderr)
        return 1
    return 0


def _sync(config, dry_run):
    path = config.catalog
    client = OllamaClient(config.ollama_url)
    before, catalog = read_catalog(path)
    after, changes = plan_sync(catalog, client, config.max_context)
    if dry_run:
        print("Dry run")
    if changes.changed and not dry_run:
        with catalog_lock(path):
            backup = replace_catalog(path, before, encode_catalog(after), create_backup)
        print(f"Backup: {backup}")
    if not changes.changed:
        print("Catalog is up to date.")
    print(f"Added: {len(changes.added)}")
    print(f"Updated: {len(changes.updated)}")
    print(f"Removed: {len(changes.removed)}")
    print(f"Skipped: {len(changes.skipped)}")
    print(f"Total catalog entries: {len(after['models'])}")
    for label, names in (
        ("ADDED", changes.added), ("UPDATED", changes.updated), ("REMOVED", changes.removed)
    ):
        for name in names:
            print(f"  {label}: {name}")
    for name, reason in changes.skipped:
        print(f"  SKIPPED: {name} — {reason}")


def _backups(path):
    print("Codex model catalog backups:")
    for backup in list_backups(path):
        info = backup.stat()
        modified = datetime.fromtimestamp(info.st_mtime).isoformat(sep=" ", timespec="seconds")
        print(f"{modified}  {info.st_size:>10} bytes  {backup.name}")


def _purge(path, retain, dry_run):
    lock = catalog_lock(path) if not dry_run and path.parent.exists() else nullcontext()
    with lock:
        backups = list_backups(path)
        removed = 0
        for backup in backups[retain:]:
            removed += backup.stat().st_size
            if not dry_run:
                backup.unlink()
            print(f"{'Would remove' if dry_run else 'Removed'}: {backup.name}")
        print(f"Backups {'to remove' if dry_run else 'removed'}:  {max(0, len(backups) - retain)}")
        print(f"Backups retained: {min(retain, len(backups))}")
        print(f"Space {'recoverable' if dry_run else 'recovered'}:  {removed / 1024 / 1024:.2f} MB")


def _status(path):
    models = read_catalog(path)[1]["models"]
    visibility = Counter(model.get("visibility") for model in models)
    providers = Counter(provider(model) for model in models)
    print(json.dumps({
        "total": len(models),
        "visible": visibility["list"],
        "hidden": visibility["hide"],
        "ollama": providers["Ollama"] + providers["Ollama Cloud"],
        "openai": providers[None],
        "ollama_local": providers["Ollama"],
        "ollama_cloud": providers["Ollama Cloud"],
    }, indent=2))


def _doctor(config):
    status = 0
    try:
        _, catalog = read_catalog(config.catalog)
        print(f"Catalog: OK ({len(catalog['models'])} entries) — {config.catalog}")
    except (CatalogError, OSError) as exc:
        status = 1
        print(f"Catalog: {exc}", file=sys.stderr)
    try:
        client = OllamaClient(config.ollama_url)
        installed = client.installed()
        print(f"Ollama: OK ({len(installed)} installed models) — {client.url}")
    except (OllamaError, OSError, ValueError) as exc:
        status = 1
        print(f"Ollama: {exc}", file=sys.stderr)
    return status


def _restore(path, name, dry_run):
    lock = nullcontext() if dry_run else catalog_lock(path)
    with lock:
        source = select_backup(path, name)
        after, backup_catalog = read_catalog(source)
        if path.exists() or path.is_symlink():
            before = read_catalog_bytes(path)
            try:
                current_catalog = decode_catalog(before, path)
            except CatalogError:
                current_catalog = None
            if current_catalog == backup_catalog:
                print(f"Catalog already matches {source.name}.")
                return
        else:
            before = None
        if dry_run:
            print(f"Would restore: {source.name}")
            return
        backup = replace_catalog(path, before, after, create_backup)
    print(f"Restored: {source.name}")
    if backup:
        print(f"Backup: {backup}")
