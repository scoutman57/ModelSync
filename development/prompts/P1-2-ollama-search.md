# P1-2 — Ollama library search

**Target:** 0.2.0  
**Dependency:** P1-1 accepted  
**Scope:** Implement read-only search; do not download models.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Verify current Ollama library discovery interfaces before implementation; use an official documented interface where available. If no stable search API exists, document the supported fallback and its limitations; do not invent an API.
2. Implement `search ollama QUERY` with bounded results, clear names/tags/source links, and actionable no-result/network errors. Distinguish installed results from remote registry results.
3. Avoid importing third-party code or scraping brittle UI without an explicit documented decision. Keep offline behavior understandable.

## Acceptance criteria

- Deterministic tests use fixtures and mocked requests; no live network required in CI.
- Output never claims registry results when only local matches are available.
- Usage and known limitations documented.

## Completion report and stop point

Write `development/reports/P1-2-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
