# P3-1 — Safetensors conversion and quantization design

**Target:** 0.3.0  
**Dependency:** P2-2 accepted and v0.2.0 release gate passed  
**Scope:** Design only; no installation, conversion or download.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Inspect supported llama.cpp conversion tools and version compatibility; distinguish binary packages from converter script and its optional Python dependencies. Verify official instructions before specifying commands.
2. Document architecture support, trusted conversion source, tokenizer/config requirements, split weights, direct Safetensors import where supported, GGUF conversion and quantization boundaries.
3. Define output naming, output types, quantization options (e.g. Q4_K_M, Q5_K_M, Q8_0), required intermediate storage and cleanup, dependency isolation, cancellation and safe error behavior.
4. Define optional download-to-convert workflow, hardware limits and explicit preflight for expensive operations. No claim that all models can be converted.

## Acceptance criteria

- Design saved in development/design/P3-1-conversion-architecture.md.
- Owner approval required before implementation.
- No dependency changes or live conversion.

## Completion report and stop point

Write `development/reports/P3-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
