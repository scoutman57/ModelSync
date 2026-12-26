# P6-1 — Optional automation and packaging

**Target:** 0.6.0  
**Dependency:** P5-1 accepted  
**Scope:** Build opt-in automation and reproducible release packaging.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Add optional user-controlled scheduled catalog sync (macOS LaunchAgent/Linux user timer only after explicit install). Do not automatically download or delete models. Avoid overlapping runs; handle Ollama offline and catalog regeneration.
2. Provide install, status, disable and uninstall documentation/commands with safe defaults. Avoid log secrets; use bounded logs.
3. Finalize pip/optional extras packaging, CLI entry point, shell integration, CI on supported Python versions/platforms, clean checkout tests, and release artifacts. Keep user’s existing dotfile wrapper compatible.
4. Document known Codex GUI catalog reload requirements and that catalog visibility does not guarantee routing or agent tool compatibility.

## Acceptance criteria

- Automation tests generate configs in temp directories; never install timers in CI.
- Package installation tested in isolated environment.
- No secret/local model artifacts in Git or packages.

## Completion report and stop point

Write `development/reports/P6-1-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
