# P7-1 — Stable release readiness and optional GUI decision

**Target:** 1.0.0  
**Dependency:** P6-1 accepted  
**Scope:** Readiness audit; optional GUI is design only unless separately approved.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Audit CLI docs, error handling, compatibility, security boundaries, backups and recovery, migration, packaging, and test coverage. Record outstanding limitations and severity.
2. Prepare a documented manual smoke-test matrix: OpenAI and extra Ollama inference, agent tool calling, model pull/import, repeat sync, purge/restore on disposable fixture, and platform support.
3. Propose optional GUI scope and separate milestones if useful. Do not implement a GUI or promise native live model refresh without evidence.
4. If release gates pass and owner approves, prepare version/changelog/tag instructions; do not mark 1.0.0 released before actual approval and verification.

## Acceptance criteria

- Release checklist includes evidence, not just assertions.
- All mandatory checks pass or release is blocked with documented reasons.
- Separate proposal for any GUI work.

## Completion report and stop point

Write `development/reports/P7-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
