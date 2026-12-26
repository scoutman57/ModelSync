# P1-3 — Ollama pull, update and remove

**Target:** 0.2.0  
**Dependency:** P1-2 accepted  
**Scope:** Implement model lifecycle and post-operation catalog sync.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Implement `pull ollama MODEL`, `update MODEL` and `remove MODEL` with explicit model names; if adding bulk update, require explicit `--all` and separate cloud handling. No implicit bulk deletion or update.
2. Use approved API or shell-free subprocess argument lists, consistent configured Ollama host, progress and cancellation; validate inputs, propagate failures, and avoid leaking credentials.
3. Automatically synchronize once after successful mutation unless `--no-sync`; missing catalog is reported according to accepted design. If mutation succeeds but sync fails, report partial success and recovery command without undoing the model operation.
4. Implement `--dry-run` with no downloads, deletions, writes or backups; require explicit confirmation for destructive removal unless a documented noninteractive flag is supplied. Never remove shared cache blobs manually.
5. If available metadata can establish download size, check capacity and report uncertainty otherwise. Preserve existing catalog commands.

## Acceptance criteria

- Mock success, failure, interrupt, no-sync, partial success, dry-run and confirmation cases.
- One sync per successful operation/batch, no sync on failed operation.
- No actual downloads/removals in automated tests.

## Completion report and stop point

Write `development/reports/P1-3-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
