# ModelSync

ModelSync synchronizes installed Ollama models with the Codex launcher model catalog. It preserves native OpenAI definitions and visibility and labels entries as `Ollama — <name>` or `Ollama Cloud — <name>`.

## Install

ModelSync 0.1.0 supports macOS and Linux with Python 3.9 or later. The CLI has no runtime dependencies outside the Python standard library. From a checkout, install with `python3 -m pip install .` in your Python environment, or run `python3 -m modelsync` from the repository root. If you use the dotfiles integration, source [integrations/general.ai-model-sync](integrations/general.ai-model-sync) in Bash or Zsh after installing the CLI on `PATH`.

## Use

Start Ollama and make sure the Codex launcher has created its catalog. Preview changes, then apply them when ready.

```sh
model-sync doctor
model-sync sync --dry-run
model-sync sync
model-sync status
```

| Command | Operation |
| --- | --- |
| `model-sync` or `model-sync sync` | Add and refresh eligible Ollama models and remove stale Ollama entries. |
| `model-sync list` | Print visible model names. |
| `model-sync status` | Report totals, visibility, and provider counts as JSON. |
| `model-sync backups` | List backups newest first. |
| `model-sync purge` | Retain the three newest backups. Override with `--retain COUNT`. |
| `model-sync restore [BACKUP]` | Restore a backup by filename. Omit the name to restore the newest backup. |
| `model-sync doctor` | Check catalog readability and the Ollama inventory endpoint. |
| `model-sync help [COMMAND]` | Show general or command-specific help. |
| `model-sync version` | Show the installed version. |

`--dry-run` previews `sync`, `purge`, and `restore` without writing. ModelSync uses the Ollama API to determine completion, vision, and tool capabilities. An unavailable or invalid inventory stops synchronization before any changes. If only one model’s details are unavailable, the CLI reports it and retains its existing entry.

| Setting | CLI option | Environment | Default |
| --- | --- | --- | --- |
| Codex catalog | `--catalog PATH` | `MODELSYNC_CATALOG` | `${CODEX_HOME:-$HOME/.codex}/ollama-launch-models.json` |
| Ollama API | `--ollama-url URL` | `OLLAMA_HOST` | `http://127.0.0.1:11434` |
| Maximum context | `--max-context TOKENS` | `MODELSYNC_MAX_CONTEXT` | `32768` |

CLI flags take precedence over environment variables. ModelSync only manages the selected catalog and its adjacent backups. See the [catalog and recovery guide](docs/catalog.md) for migration and backup behavior.

## Development

```sh
python3 -m unittest discover -s tests -v
```

Tests mock the Ollama API and write catalogs in temporary directories.

ModelSync is [MIT licensed](LICENSE). See the [changelog](CHANGELOG.md) and [roadmap](ROADMAP.md).
