# P2-1 — Hugging Face search and repository inspection

**Target:** 0.2.0  
**Dependency:** P1-3 accepted  
**Scope:** Read-only Hugging Face integration.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Verify current supported Hugging Face Hub API/client interfaces. Choose standard library or an optional dependency with documented install extras.
2. Implement `search hf QUERY` and repository/file inspection with result limit, repository ID, model task, format, license/gated status and available GGUF variants/size when metadata exists.
3. Handle rate limits, gated/private access and unavailable metadata clearly. Use established Hugging Face authentication mechanisms only; never log or store tokens in the project or catalog.
4. Classify GGUF, Safetensors, unsupported, and ambiguous formats based on evidence. Do not assume all architectures can be imported.

## Acceptance criteria

- Mock public/gated/private, missing metadata, rate limits, mixed formats and no matches.
- No model download or remote-code execution.
- Optional dependency absence does not break base CLI.

## Completion report and stop point

Write `development/reports/P2-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
