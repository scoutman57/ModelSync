# P1-1 — Ollama inventory and model metadata

**Target:** 0.2.0  
**Dependency:** P0-3 accepted  
**Scope:** Read-only model management.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Implement `installed` and `info MODEL` with human-readable output and optional JSON output using validated API records.
2. Display model name, digest, size, modified time, family/parameter size/quantization if supplied, context, capabilities, cloud/remote distinction; missing fields remain unknown.
3. Expose duplicate digest aliases without silently deleting them; support embedding/noncompletion records in inventory, while retaining catalog eligibility rules.
4. Expand `doctor` to report Ollama/API status and tool presence (ollama, hf, llama-cli, llama-quantize, converter), Python and platform; missing optional tools must not break ordinary sync.

## Acceptance criteria

- Tests cover local, cloud, embedding, duplicates, missing metadata, malformed API response and unavailable server.
- Commands are read-only, and no catalog is needed for inventory/info.
- README help examples match actual CLI.

## Completion report and stop point

Write `development/reports/P1-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
