"""Create, enumerate, and prune catalog backups."""

from datetime import datetime
import os

from .catalog import CatalogError


def list_backups(catalog):
    prefix = f"{catalog.name}.backup."
    if not catalog.parent.exists():
        return []
    backups = (
        path for path in catalog.parent.iterdir()
        if path.name.startswith(prefix)
        and path.name != prefix
        and not path.is_symlink()
        and path.is_file()
    )
    return sorted(
        backups, key=lambda path: (path.stat().st_mtime_ns, path.name), reverse=True
    )


def create_backup(catalog, content):
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    base = f"{catalog.name}.backup.{timestamp}"
    backup = catalog.with_name(base)
    suffix = 0
    while True:
        try:
            fd = os.open(backup, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError:
            suffix += 1
            backup = catalog.with_name(f"{base}.{suffix}")
        else:
            break
    try:
        with os.fdopen(fd, "wb") as output:
            output.write(content)
            output.flush()
            os.fsync(output.fileno())
    except OSError:
        backup.unlink(missing_ok=True)
        raise
    return backup


def select_backup(catalog, name=None):
    backups = list_backups(catalog)
    if name is None:
        if backups:
            return backups[0]
        raise CatalogError("No catalog backups found")
    for backup in backups:
        if backup.name == name:
            return backup
    raise CatalogError(f"Unknown catalog backup: {name}")
