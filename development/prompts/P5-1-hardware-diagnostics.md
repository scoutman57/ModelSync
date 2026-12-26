# P5-1 — Hardware diagnostics and dependency management

**Target:** 0.5.0  
**Dependency:** P4-1 accepted  
**Scope:** Add advisory hardware diagnostics and explicit setup.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Expand `doctor` or add `hardware` to report OS/architecture, memory, free disk and optional accelerator information using platform-appropriate read-only probes.
2. Estimate model suitability from quantization/parameter size/file bytes and context only when metadata permits; label estimates and distinguish disk size from RAM/VRAM and KV-cache overhead.
3. Implement `setup --dry-run` to report missing optional dependencies and commands. Installation requires explicit opt-in, recognized package sources, no sudo by default, and no modifications to Codex auth/config.
4. Add optional benchmark with explicit model selection, bounded prompt/token budget, timing metrics and local/cloud warning. No background benchmarking or automatic cloud charges.

## Acceptance criteria

- Platform fixtures test absent tools and unsupported systems; no real installation or benchmark in CI.
- Uncertain hardware data is reported unknown, not invented.
- Existing lightweight sync still needs only core dependencies.

## Completion report and stop point

Write `development/reports/P5-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
