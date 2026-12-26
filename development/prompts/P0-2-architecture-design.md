# P0-2 — Design acquisition and synchronization architecture

**Target:** 0.2.0  
**Dependency:** P0-1 accepted  
**Scope:** Design proposal only; no production implementation.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Propose module interfaces for provider discovery, download, GGUF import, conversion, quantization, diagnostics and post-operation synchronization. Keep current Python 3.9+ compatibility, existing CLI and configuration precedence.
2. Document command syntax, data structures, exit codes, partial success behavior, dry-run and --no-sync semantics; decide whether an absent Codex catalog should be a warning for model operations.
3. Define model identity, Ollama endpoint/CLI host consistency, local versus remote/cloud behavior, download storage, safe paths, token handling, explicit destructive operation scope, cancellation and dependency boundaries.
4. Specify a capability mapping policy: model metadata is evidence, not proof of Codex tool support; native entries remain untouched. Review baseline gaps from P0-1 and propose only scoped fixes.
5. Define tests using mock network, subprocess, and isolated temporary paths. Document feature dependencies and release gates.

## Acceptance criteria

- Document design in development/design/P0-2-acquisition-architecture.md.
- Include at least one failure-flow example for download succeeds / catalog sync fails.
- No production code or real system changes. Wait for owner review.

## Completion report and stop point

Write `development/reports/P0-2-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
