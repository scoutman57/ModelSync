# P0-1 — Verify and freeze v0.1.0 baseline

**Target:** 0.1.x  
**Dependency:** None  
**Scope:** Verification only; do not modify production code. Identify defects for P0-2.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Read repository README, CHANGELOG, ROADMAP, pyproject, catalog, Ollama client, CLI, backups, config and tests. Record HEAD, branch, tag availability, clean/dirty state and version.
2. Run existing unittest suite; verify CLI help, version and status using temporary fixtures. Inspect whether documented purge/restore behavior is covered (including dry-run, corrupt catalog, symlinks, restore rollback and retain count).
3. Record the owner’s observed live sync: 32 entries, 19 managed Ollama, 13 native OpenAI, 28 visible, 4 hidden; first run updated 18, second dry-run reported zero updates. Do not run a live write or purge to reproduce it.
4. Inspect shell integration; identify whether it needs installation on PATH or owner’s PYTHONPATH wrapper. Confirm repository ignores build outputs, model weights, credentials, catalogs and backups.
5. Create a baseline gap list, including model routing and agent tool support as unverified; note that the existing catalog maps Ollama tools to supports_search_tool, which is not established as equivalent.

## Acceptance criteria

- Baseline evidence and commands/results recorded; tests actually run and failures reported.
- No real catalog/model files changed.
- Prior observed facts and newly verified facts clearly distinguished.

## Completion report and stop point

Write `development/reports/P0-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
