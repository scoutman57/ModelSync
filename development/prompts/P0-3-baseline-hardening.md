# P0-3 — Close approved baseline gaps

**Target:** 0.2.0  
**Dependency:** P0-2 design accepted  
**Scope:** Implement only baseline fixes accepted in P0-2.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Add or improve tests for native model preservation, idempotency, interrupted/failed writes, concurrency detection, stale removal with authoritative inventory, and backups/restore as warranted by baseline gaps.
2. Keep legacy managed-model recognition compatible. Do not claim that tool-calling support is equivalent to search support; use the approved mapping and conservative defaults.
3. Ensure no changes to live config.toml, auth, plugins, MCP or catalogs during tests. Preserve default sync command and existing flags.
4. Update catalog documentation and changelog draft for actual changes only.

## Acceptance criteria

- Full existing and new tests pass, or blockers explicitly reported.
- Native records remain structurally identical after fixture synchronization; second sync is a no-op.
- Legacy CLI commands continue to work.

## Completion report and stop point

Write `development/reports/P0-3-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
