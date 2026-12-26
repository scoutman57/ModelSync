# ModelSync — Codex task prompt index

Read `AGENTS.md` and `PROJECT_PLAN.md` first. Assign one prompt at a time from this table. Prompts are immutable task briefs except for deliberate owner-approved scope revisions. Completion reports are written after execution, not pre-filled as successful.

| ID | Task | Target | Prompt | Completion report |
| --- | --- | --- | --- | --- |
| P0-1 | Verify and freeze v0.1.0 baseline | 0.1.x | [Read prompt](development/prompts/P0-1-baseline-verification.md) | `development/reports/P0-1-completion-report.md` |
| P0-2 | Design acquisition and synchronization architecture | 0.2.0 | [Read prompt](development/prompts/P0-2-architecture-design.md) | `development/reports/P0-2-completion-report.md` |
| P0-3 | Close approved baseline gaps | 0.2.0 | [Read prompt](development/prompts/P0-3-baseline-hardening.md) | `development/reports/P0-3-completion-report.md` |
| P1-1 | Ollama inventory and model metadata | 0.2.0 | [Read prompt](development/prompts/P1-1-ollama-inventory.md) | `development/reports/P1-1-completion-report.md` |
| P1-2 | Ollama library search | 0.2.0 | [Read prompt](development/prompts/P1-2-ollama-search.md) | `development/reports/P1-2-completion-report.md` |
| P1-3 | Ollama pull, update and remove | 0.2.0 | [Read prompt](development/prompts/P1-3-ollama-lifecycle.md) | `development/reports/P1-3-completion-report.md` |
| P2-1 | Hugging Face search and repository inspection | 0.2.0 | [Read prompt](development/prompts/P2-1-huggingface-search.md) | `development/reports/P2-1-completion-report.md` |
| P2-2 | Hugging Face GGUF acquisition and local import | 0.2.0 | [Read prompt](development/prompts/P2-2-gguf-import.md) | `development/reports/P2-2-completion-report.md` |
| P3-1 | Safetensors conversion and quantization design | 0.3.0 | [Read prompt](development/prompts/P3-1-conversion-design.md) | `development/reports/P3-1-completion-report.md` |
| P3-2 | Implement conversion and quantization | 0.3.0 | [Read prompt](development/prompts/P3-2-conversion-implementation.md) | `development/reports/P3-2-completion-report.md` |
| P4-1 | Discover Jan.ai and LM Studio models | 0.4.0 | [Read prompt](development/prompts/P4-1-external-discovery.md) | `development/reports/P4-1-completion-report.md` |
| P5-1 | Hardware diagnostics and dependency management | 0.5.0 | [Read prompt](development/prompts/P5-1-hardware-diagnostics.md) | `development/reports/P5-1-completion-report.md` |
| P6-1 | Optional automation and packaging | 0.6.0 | [Read prompt](development/prompts/P6-1-automation-packaging.md) | `development/reports/P6-1-completion-report.md` |
| P7-1 | Stable release readiness and optional GUI decision | 1.0.0 | [Read prompt](development/prompts/P7-1-release-readiness.md) | `development/reports/P7-1-completion-report.md` |

## How to assign a task

In Codex, from the ModelSync workspace:

> Read AGENTS.md, PROJECT_PLAN.md, AGENT_PROMPTS.md and development/prompts/P0-1-baseline-verification.md. Execute only P0-1. Save its completion report at the specified path. Commit the report and plan updates, push to the existing repository, then stop.

After reviewing the report, the owner records acceptance in `PROJECT_PLAN.md` and assigns the next prompt. If blocked, resolve the blocker before assigning dependent work. Use a new conversation for each task if practical; the repo holds the durable context.
