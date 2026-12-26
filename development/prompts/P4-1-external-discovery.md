# P4-1 — Discover Jan.ai and LM Studio models

**Target:** 0.4.0  
**Dependency:** P3-2 accepted  
**Scope:** Read-only discovery with explicit imports.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Verify documented/candidate storage paths for Jan and LM Studio on macOS and Linux; allow explicit roots and custom storage. Do not assume a fixed path is authoritative.
2. Implement `discover [jan|lmstudio|all]` showing GGUF files, sizes, candidate sidecars and provenance. Restrict scan to specified or known directories, handle permissions and symlinks safely, deduplicate by canonical path.
3. Offer an explicit import by path through existing pipeline; do not copy, modify, move or delete models belonging to other apps during discovery.
4. Identify duplicate digest/hash where available and provide optional hashing (not mandatory for huge files).

## Acceptance criteria

- Temporary directory tests cover missing roots, unreadable paths, symlinks, duplicate names, split files.
- No unrelated home directories scanned; discovery is read-only.
- Import continues to use P2-2 safety checks.

## Completion report and stop point

Write `development/reports/P4-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
