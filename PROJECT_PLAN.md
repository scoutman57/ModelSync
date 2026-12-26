# ModelSync — project TODO and development plan

This is the actionable checklist. `ROADMAP.md` remains the high-level product roadmap; `AGENTS.md` defines the development protocol; `AGENT_PROMPTS.md` indexes individual prompts and reports. Work one milestone at a time and require owner review before moving on.

## Current baseline — v0.1.0

Repository: `scoutman57/ModelSync` (`main`). The README, changelog, CLI, catalog and Ollama implementation were read from GitHub on 2026-12-26. The owner verified on macOS that help, version, doctor, status, dry-run, actual synchronization and a subsequent no-op dry-run work. Observed catalog: 32 total, 28 visible, 4 hidden, 19 Ollama local, 13 native OpenAI. Ollama inventory: 22; `phonon` and embedding model excluded, one cloud model returned HTTP 410. First standalone write updated 18; second dry-run reported zero changes. These are owner observations, not independent test executions. The source documents purge/restore and mock tests; independent verification and GUI inference for extra models remain pending.

### Baseline checklist

- [x] Standalone Python CLI and dotfile wrapper run on owner's Mac.
- [x] Catalog and Ollama connectivity, status, dry-run, actual write and repeat no-op confirmed by owner.
- [x] Backup path reported by successful live sync.
- [x] Independently execute repository tests, verify backup purge/restore with fixtures and inspect Git/tag status (P0-1).
- [ ] Verify approved baseline hardening (P0-3).
- [ ] Independently verify extra-model inference and agent tool compatibility (manual smoke test, separate authorization).

## Status rules

`TODO` means not started; `IN PROGRESS`, `BLOCKED`, `COMPLETE — REVIEW PENDING`, and `ACCEPTED` distinguish implementation from owner approval. Update each milestone and subtask after evidence; do not check off merely planned features. All new milestones are TODO. Versions below are target release groupings, not published releases.

## Release sequence

- v0.2.0: baseline hardening, Ollama model management, Hugging Face search and GGUF acquisition/import; P0-1 through P2-2. Complete acquisition for ready-to-import GGUF first.
- v0.3.0: Safetensors conversion and quantization, P3-1–P3-2.
- v0.4.0: Jan/LM Studio discovery, P4-1.
- v0.5.0: hardware/dependency diagnostics and benchmark, P5-1.
- v0.6.0: optional automation and packaging, P6-1.
- v1.0.0: stable release audit, P7-1; optional GUI remains design-only until approved.

Each release requires accepted tasks, passing tests, updated README/CHANGELOG/ROADMAP as needed, version consistency, isolated package smoke test where applicable, explicit owner approval for live tests and release/tag/push. Do not tag each task as a release. If a release is blocked, do not proceed past a gate that depends on it.

## Milestone checklist


### P0-1 — Verify and freeze v0.1.0 baseline (0.1.x)

**Status:** COMPLETE — REVIEW PENDING  
**Dependency:** None  
**Scope:** Verification only; do not modify production code. Identify defects for P0-2.  
**Prompt:** [P0-1](development/prompts/P0-1-baseline-verification.md)  
**Report:** `development/reports/P0-1-completion-report.md`

- [x] Read repository README, CHANGELOG, ROADMAP, pyproject, catalog, Ollama client, CLI, backups, config and tests. Record HEAD, branch, tag availability, clean/dirty state and version.
- [x] Run existing unittest suite; verify CLI help, version and status using temporary fixtures. Inspect whether documented purge/restore behavior is covered (including dry-run, corrupt catalog, symlinks, restore rollback and retain count).
- [x] Record the owner’s observed live sync: 32 entries, 19 managed Ollama, 13 native OpenAI, 28 visible, 4 hidden; first run updated 18, second dry-run reported zero updates. Do not run a live write or purge to reproduce it.
- [x] Inspect shell integration; identify whether it needs installation on PATH or owner’s PYTHONPATH wrapper. Confirm repository ignores build outputs, model weights, credentials, catalogs and backups.
- [x] Create a baseline gap list, including model routing and agent tool support as unverified; note that the existing catalog maps Ollama tools to supports_search_tool, which is not established as equivalent.

**Acceptance gate**

- [x] Baseline evidence and commands/results recorded; tests actually run and failures reported.
- [x] No real catalog/model files changed.
- [x] Prior observed facts and newly verified facts clearly distinguished.
- [x] Completion report committed; owner review pending until explicitly accepted.

### P0-2 — Design acquisition and synchronization architecture (0.2.0)

**Status:** TODO  
**Dependency:** P0-1 accepted  
**Scope:** Design proposal only; no production implementation.  
**Prompt:** [P0-2](development/prompts/P0-2-architecture-design.md)  
**Report:** `development/reports/P0-2-completion-report.md`

- [ ] Propose module interfaces for provider discovery, download, GGUF import, conversion, quantization, diagnostics and post-operation synchronization. Keep current Python 3.9+ compatibility, existing CLI and configuration precedence.
- [ ] Document command syntax, data structures, exit codes, partial success behavior, dry-run and --no-sync semantics; decide whether an absent Codex catalog should be a warning for model operations.
- [ ] Define model identity, Ollama endpoint/CLI host consistency, local versus remote/cloud behavior, download storage, safe paths, token handling, explicit destructive operation scope, cancellation and dependency boundaries.
- [ ] Specify a capability mapping policy: model metadata is evidence, not proof of Codex tool support; native entries remain untouched. Review baseline gaps from P0-1 and propose only scoped fixes.
- [ ] Define tests using mock network, subprocess, and isolated temporary paths. Document feature dependencies and release gates.

**Acceptance gate**

- [ ] Document design in development/design/P0-2-acquisition-architecture.md.
- [ ] Include at least one failure-flow example for download succeeds / catalog sync fails.
- [ ] No production code or real system changes. Wait for owner review.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P0-3 — Close approved baseline gaps (0.2.0)

**Status:** TODO  
**Dependency:** P0-2 design accepted  
**Scope:** Implement only baseline fixes accepted in P0-2.  
**Prompt:** [P0-3](development/prompts/P0-3-baseline-hardening.md)  
**Report:** `development/reports/P0-3-completion-report.md`

- [ ] Add or improve tests for native model preservation, idempotency, interrupted/failed writes, concurrency detection, stale removal with authoritative inventory, and backups/restore as warranted by baseline gaps.
- [ ] Keep legacy managed-model recognition compatible. Do not claim that tool-calling support is equivalent to search support; use the approved mapping and conservative defaults.
- [ ] Ensure no changes to live config.toml, auth, plugins, MCP or catalogs during tests. Preserve default sync command and existing flags.
- [ ] Update catalog documentation and changelog draft for actual changes only.

**Acceptance gate**

- [ ] Full existing and new tests pass, or blockers explicitly reported.
- [ ] Native records remain structurally identical after fixture synchronization; second sync is a no-op.
- [ ] Legacy CLI commands continue to work.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P1-1 — Ollama inventory and model metadata (0.2.0)

**Status:** TODO  
**Dependency:** P0-3 accepted  
**Scope:** Read-only model management.  
**Prompt:** [P1-1](development/prompts/P1-1-ollama-inventory.md)  
**Report:** `development/reports/P1-1-completion-report.md`

- [ ] Implement `installed` and `info MODEL` with human-readable output and optional JSON output using validated API records.
- [ ] Display model name, digest, size, modified time, family/parameter size/quantization if supplied, context, capabilities, cloud/remote distinction; missing fields remain unknown.
- [ ] Expose duplicate digest aliases without silently deleting them; support embedding/noncompletion records in inventory, while retaining catalog eligibility rules.
- [ ] Expand `doctor` to report Ollama/API status and tool presence (ollama, hf, llama-cli, llama-quantize, converter), Python and platform; missing optional tools must not break ordinary sync.

**Acceptance gate**

- [ ] Tests cover local, cloud, embedding, duplicates, missing metadata, malformed API response and unavailable server.
- [ ] Commands are read-only, and no catalog is needed for inventory/info.
- [ ] README help examples match actual CLI.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P1-2 — Ollama library search (0.2.0)

**Status:** TODO  
**Dependency:** P1-1 accepted  
**Scope:** Implement read-only search; do not download models.  
**Prompt:** [P1-2](development/prompts/P1-2-ollama-search.md)  
**Report:** `development/reports/P1-2-completion-report.md`

- [ ] Verify current Ollama library discovery interfaces before implementation; use an official documented interface where available. If no stable search API exists, document the supported fallback and its limitations; do not invent an API.
- [ ] Implement `search ollama QUERY` with bounded results, clear names/tags/source links, and actionable no-result/network errors. Distinguish installed results from remote registry results.
- [ ] Avoid importing third-party code or scraping brittle UI without an explicit documented decision. Keep offline behavior understandable.

**Acceptance gate**

- [ ] Deterministic tests use fixtures and mocked requests; no live network required in CI.
- [ ] Output never claims registry results when only local matches are available.
- [ ] Usage and known limitations documented.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P1-3 — Ollama pull, update and remove (0.2.0)

**Status:** TODO  
**Dependency:** P1-2 accepted  
**Scope:** Implement model lifecycle and post-operation catalog sync.  
**Prompt:** [P1-3](development/prompts/P1-3-ollama-lifecycle.md)  
**Report:** `development/reports/P1-3-completion-report.md`

- [ ] Implement `pull ollama MODEL`, `update MODEL` and `remove MODEL` with explicit model names; if adding bulk update, require explicit `--all` and separate cloud handling. No implicit bulk deletion or update.
- [ ] Use approved API or shell-free subprocess argument lists, consistent configured Ollama host, progress and cancellation; validate inputs, propagate failures, and avoid leaking credentials.
- [ ] Automatically synchronize once after successful mutation unless `--no-sync`; missing catalog is reported according to accepted design. If mutation succeeds but sync fails, report partial success and recovery command without undoing the model operation.
- [ ] Implement `--dry-run` with no downloads, deletions, writes or backups; require explicit confirmation for destructive removal unless a documented noninteractive flag is supplied. Never remove shared cache blobs manually.
- [ ] If available metadata can establish download size, check capacity and report uncertainty otherwise. Preserve existing catalog commands.

**Acceptance gate**

- [ ] Mock success, failure, interrupt, no-sync, partial success, dry-run and confirmation cases.
- [ ] One sync per successful operation/batch, no sync on failed operation.
- [ ] No actual downloads/removals in automated tests.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P2-1 — Hugging Face search and repository inspection (0.2.0)

**Status:** TODO  
**Dependency:** P1-3 accepted  
**Scope:** Read-only Hugging Face integration.  
**Prompt:** [P2-1](development/prompts/P2-1-huggingface-search.md)  
**Report:** `development/reports/P2-1-completion-report.md`

- [ ] Verify current supported Hugging Face Hub API/client interfaces. Choose standard library or an optional dependency with documented install extras.
- [ ] Implement `search hf QUERY` and repository/file inspection with result limit, repository ID, model task, format, license/gated status and available GGUF variants/size when metadata exists.
- [ ] Handle rate limits, gated/private access and unavailable metadata clearly. Use established Hugging Face authentication mechanisms only; never log or store tokens in the project or catalog.
- [ ] Classify GGUF, Safetensors, unsupported, and ambiguous formats based on evidence. Do not assume all architectures can be imported.

**Acceptance gate**

- [ ] Mock public/gated/private, missing metadata, rate limits, mixed formats and no matches.
- [ ] No model download or remote-code execution.
- [ ] Optional dependency absence does not break base CLI.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P2-2 — Hugging Face GGUF acquisition and local import (0.2.0)

**Status:** TODO  
**Dependency:** P2-1 accepted  
**Scope:** Implement supported GGUF download/import with auto-sync.  
**Prompt:** [P2-2](development/prompts/P2-2-gguf-import.md)  
**Report:** `development/reports/P2-2-completion-report.md`

- [ ] Implement `pull hf REPO [--file FILE | --quant QUANT]` and `import PATH --name NAME` for compatible GGUF. Prefer an officially supported Ollama HF reference where suitable; otherwise use resumable, revision-aware Hub download and a temporary Modelfile/import pipeline.
- [ ] Make file selection explicit for ambiguity, distinguish split GGUF and vision projector sidecars, and reject unsupported or incomplete bundles clearly. Validate GGUF magic/metadata and supported import requirements before registering.
- [ ] Check free disk space on actual destination, report expected download and temporary space, keep downloads resumable, avoid overwriting files or existing model names without explicit authorization.
- [ ] Use safe local paths, subprocess argument lists, no shell interpolation, and no remote custom code execution. Preserve model provenance (repo, revision, filename, quantization) without embedding credentials.
- [ ] Run auto-sync once only after successful registration; document fallback when Codex is absent. Surface failures with cleanup/retry guidance and never delete original downloaded files automatically.

**Acceptance gate**

- [ ] Fixture GGUF headers, mocked HF and Ollama, ambiguous file, split/vision unsupported paths, name collision, low disk and cancellation tested.
- [ ] No actual multi-GB downloads during tests.
- [ ] Successful imports invoke sync once; failures do not.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P3-1 — Safetensors conversion and quantization design (0.3.0)

**Status:** TODO  
**Dependency:** P2-2 accepted and v0.2.0 release gate passed  
**Scope:** Design only; no installation, conversion or download.  
**Prompt:** [P3-1](development/prompts/P3-1-conversion-design.md)  
**Report:** `development/reports/P3-1-completion-report.md`

- [ ] Inspect supported llama.cpp conversion tools and version compatibility; distinguish binary packages from converter script and its optional Python dependencies. Verify official instructions before specifying commands.
- [ ] Document architecture support, trusted conversion source, tokenizer/config requirements, split weights, direct Safetensors import where supported, GGUF conversion and quantization boundaries.
- [ ] Define output naming, output types, quantization options (e.g. Q4_K_M, Q5_K_M, Q8_0), required intermediate storage and cleanup, dependency isolation, cancellation and safe error behavior.
- [ ] Define optional download-to-convert workflow, hardware limits and explicit preflight for expensive operations. No claim that all models can be converted.

**Acceptance gate**

- [ ] Design saved in development/design/P3-1-conversion-architecture.md.
- [ ] Owner approval required before implementation.
- [ ] No dependency changes or live conversion.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P3-2 — Implement conversion and quantization (0.3.0)

**Status:** TODO  
**Dependency:** P3-1 design accepted  
**Scope:** Implement supported conversion and quantization paths.  
**Prompt:** [P3-2](development/prompts/P3-2-conversion-implementation.md)  
**Report:** `development/reports/P3-2-completion-report.md`

- [ ] Implement `convert PATH` and `quantize FILE QUANT` using verified existing llama.cpp tools or configurable converter path. Accept output path and type; require explicit overwrite and protect input weights.
- [ ] Implement optional `pull hf` conversion for supported architectures only; prefer prequantized GGUF or supported direct import when requested and valid.
- [ ] Check converter dependencies, architecture and tokenizer/config presence, disk space and output integrity. Provide actionable error on unsupported architecture or missing dependency. Do not execute remote code by default.
- [ ] Use a staged output and atomically finalize on success where practical. No auto-registration on failure; allow explicit import/name and auto-sync after registration.

**Acceptance gate**

- [ ] Mock subprocesses and tiny test fixtures; assert exact argv, failure/interrupt, insufficient space, collision and no-sync behavior.
- [ ] Document commands, conversion prerequisites and limitations.
- [ ] No large conversion in CI.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P4-1 — Discover Jan.ai and LM Studio models (0.4.0)

**Status:** TODO  
**Dependency:** P3-2 accepted  
**Scope:** Read-only discovery with explicit imports.  
**Prompt:** [P4-1](development/prompts/P4-1-external-discovery.md)  
**Report:** `development/reports/P4-1-completion-report.md`

- [ ] Verify documented/candidate storage paths for Jan and LM Studio on macOS and Linux; allow explicit roots and custom storage. Do not assume a fixed path is authoritative.
- [ ] Implement `discover [jan|lmstudio|all]` showing GGUF files, sizes, candidate sidecars and provenance. Restrict scan to specified or known directories, handle permissions and symlinks safely, deduplicate by canonical path.
- [ ] Offer an explicit import by path through existing pipeline; do not copy, modify, move or delete models belonging to other apps during discovery.
- [ ] Identify duplicate digest/hash where available and provide optional hashing (not mandatory for huge files).

**Acceptance gate**

- [ ] Temporary directory tests cover missing roots, unreadable paths, symlinks, duplicate names, split files.
- [ ] No unrelated home directories scanned; discovery is read-only.
- [ ] Import continues to use P2-2 safety checks.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P5-1 — Hardware diagnostics and dependency management (0.5.0)

**Status:** TODO  
**Dependency:** P4-1 accepted  
**Scope:** Add advisory hardware diagnostics and explicit setup.  
**Prompt:** [P5-1](development/prompts/P5-1-hardware-diagnostics.md)  
**Report:** `development/reports/P5-1-completion-report.md`

- [ ] Expand `doctor` or add `hardware` to report OS/architecture, memory, free disk and optional accelerator information using platform-appropriate read-only probes.
- [ ] Estimate model suitability from quantization/parameter size/file bytes and context only when metadata permits; label estimates and distinguish disk size from RAM/VRAM and KV-cache overhead.
- [ ] Implement `setup --dry-run` to report missing optional dependencies and commands. Installation requires explicit opt-in, recognized package sources, no sudo by default, and no modifications to Codex auth/config.
- [ ] Add optional benchmark with explicit model selection, bounded prompt/token budget, timing metrics and local/cloud warning. No background benchmarking or automatic cloud charges.

**Acceptance gate**

- [ ] Platform fixtures test absent tools and unsupported systems; no real installation or benchmark in CI.
- [ ] Uncertain hardware data is reported unknown, not invented.
- [ ] Existing lightweight sync still needs only core dependencies.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P6-1 — Optional automation and packaging (0.6.0)

**Status:** TODO  
**Dependency:** P5-1 accepted  
**Scope:** Build opt-in automation and reproducible release packaging.  
**Prompt:** [P6-1](development/prompts/P6-1-automation-packaging.md)  
**Report:** `development/reports/P6-1-completion-report.md`

- [ ] Add optional user-controlled scheduled catalog sync (macOS LaunchAgent/Linux user timer only after explicit install). Do not automatically download or delete models. Avoid overlapping runs; handle Ollama offline and catalog regeneration.
- [ ] Provide install, status, disable and uninstall documentation/commands with safe defaults. Avoid log secrets; use bounded logs.
- [ ] Finalize pip/optional extras packaging, CLI entry point, shell integration, CI on supported Python versions/platforms, clean checkout tests, and release artifacts. Keep user’s existing dotfile wrapper compatible.
- [ ] Document known Codex GUI catalog reload requirements and that catalog visibility does not guarantee routing or agent tool compatibility.

**Acceptance gate**

- [ ] Automation tests generate configs in temp directories; never install timers in CI.
- [ ] Package installation tested in isolated environment.
- [ ] No secret/local model artifacts in Git or packages.
- [ ] Completion report committed; owner review pending until explicitly accepted.

### P7-1 — Stable release readiness and optional GUI decision (1.0.0)

**Status:** TODO  
**Dependency:** P6-1 accepted  
**Scope:** Readiness audit; optional GUI is design only unless separately approved.  
**Prompt:** [P7-1](development/prompts/P7-1-release-readiness.md)  
**Report:** `development/reports/P7-1-completion-report.md`

- [ ] Audit CLI docs, error handling, compatibility, security boundaries, backups and recovery, migration, packaging, and test coverage. Record outstanding limitations and severity.
- [ ] Prepare a documented manual smoke-test matrix: OpenAI and extra Ollama inference, agent tool calling, model pull/import, repeat sync, purge/restore on disposable fixture, and platform support.
- [ ] Propose optional GUI scope and separate milestones if useful. Do not implement a GUI or promise native live model refresh without evidence.
- [ ] If release gates pass and owner approves, prepare version/changelog/tag instructions; do not mark 1.0.0 released before actual approval and verification.

**Acceptance gate**

- [ ] Release checklist includes evidence, not just assertions.
- [ ] All mandatory checks pass or release is blocked with documented reasons.
- [ ] Separate proposal for any GUI work.
- [ ] Completion report committed; owner review pending until explicitly accepted.

## Cross-cutting backlog (not assigned work)

- [ ] Per-model context overrides and custom model ordering; assess after acquisition.
- [ ] Model provenance/export and reproducible manifests; evaluate after import.
- [ ] Windows support: resolve platform-specific catalog locking and installation first.
- [ ] Optional GUI: scope after CLI stability.
- [ ] Consider additional model managers only with separately approved milestones.
