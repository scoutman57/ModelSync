# Catalog and recovery

If you previously sourced the dotfiles wrapper, point that sourcing line at the new integration or remove it so your shell resolves the installed command. An already loaded Bash or Zsh function takes precedence over the executable until the function is replaced or removed. You can test the executable directly with `command model-sync sync --dry-run`.

## How synchronization works

The CLI reads `/api/tags` and asks `/api/show` for each distinct model. It includes models with the completion capability, adds image input for vision models, and maps Ollama's `tools` capability to the existing Codex `supports_search_tool` catalog field. It uses the model architecture's reported context length when available, then checks the other context fields and finally falls back to 32,768 tokens. The configured ceiling applies to all Ollama model context windows.

The CLI recognizes entries from the old script by their exact display name and description. Existing Ollama settings outside ModelSync's managed fields are preserved. When creating a model, ModelSync uses an existing Ollama definition as a template if one is available. A successful inventory removes stale entries and drops duplicate Ollama entries. Native definitions take priority over Ollama entries with the same slug. An empty, valid inventory removes all managed entries. If an individual model's details fail, its existing entry is kept and the error is printed in the summary.

## Backups and restore

A changed catalog is replaced atomically, and its previous contents are saved to an adjacent timestamped backup. An up-to-date sync leaves the catalog and backups alone. Run `model-sync backups` to see backup names. Purge keeps the three most recently modified backups by default, including backups created by the legacy script. Inspect a purge with `model-sync purge --dry-run` before changing retention.

Restore replaces the full catalog with a validated snapshot, including the native definitions and visibility saved in that snapshot. It backs up the current catalog if its contents differ, and can recover a missing or damaged catalog. If restoring a particular snapshot, pass the filename shown by `model-sync backups`. Use `model-sync restore --dry-run BACKUP` to check the selected file first.
