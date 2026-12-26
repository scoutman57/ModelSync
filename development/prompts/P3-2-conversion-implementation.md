# P3-2 — Implement conversion and quantization

**Target:** 0.3.0  
**Dependency:** P3-1 design accepted  
**Scope:** Implement supported conversion and quantization paths.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Implement `convert PATH` and `quantize FILE QUANT` using verified existing llama.cpp tools or configurable converter path. Accept output path and type; require explicit overwrite and protect input weights.
2. Implement optional `pull hf` conversion for supported architectures only; prefer prequantized GGUF or supported direct import when requested and valid.
3. Check converter dependencies, architecture and tokenizer/config presence, disk space and output integrity. Provide actionable error on unsupported architecture or missing dependency. Do not execute remote code by default.
4. Use a staged output and atomically finalize on success where practical. No auto-registration on failure; allow explicit import/name and auto-sync after registration.

## Acceptance criteria

- Mock subprocesses and tiny test fixtures; assert exact argv, failure/interrupt, insufficient space, collision and no-sync behavior.
- Document commands, conversion prerequisites and limitations.
- No large conversion in CI.

## Completion report and stop point

Write `development/reports/P3-2-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
