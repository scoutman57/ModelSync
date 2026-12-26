# P2-2 — Hugging Face GGUF acquisition and local import

**Target:** 0.2.0  
**Dependency:** P2-1 accepted  
**Scope:** Implement supported GGUF download/import with auto-sync.

## Preflight

Read `AGENTS.md`, `PROJECT_PLAN.md`, and the relevant prior milestone reports/designs. Record repository baseline and confirm dependencies. Follow the repository development and reporting protocol. Do not implement another milestone.

## Assigned work

1. Implement `pull hf REPO [--file FILE | --quant QUANT]` and `import PATH --name NAME` for compatible GGUF. Prefer an officially supported Ollama HF reference where suitable; otherwise use resumable, revision-aware Hub download and a temporary Modelfile/import pipeline.
2. Make file selection explicit for ambiguity, distinguish split GGUF and vision projector sidecars, and reject unsupported or incomplete bundles clearly. Validate GGUF magic/metadata and supported import requirements before registering.
3. Check free disk space on actual destination, report expected download and temporary space, keep downloads resumable, avoid overwriting files or existing model names without explicit authorization.
4. Use safe local paths, subprocess argument lists, no shell interpolation, and no remote custom code execution. Preserve model provenance (repo, revision, filename, quantization) without embedding credentials.
5. Run auto-sync once only after successful registration; document fallback when Codex is absent. Surface failures with cleanup/retry guidance and never delete original downloaded files automatically.

## Acceptance criteria

- Fixture GGUF headers, mocked HF and Ollama, ambiguous file, split/vision unsupported paths, name collision, low disk and cancellation tested.
- No actual multi-GB downloads during tests.
- Successful imports invoke sync once; failures do not.

## Completion report and stop point

Write `development/reports/P2-2-completion-report.md` using `development/REPORT_TEMPLATE.md`. Include actual changes, commands/results, acceptance evidence, blockers, starting and implementation/design commit SHA. Update only this milestone in `PROJECT_PLAN.md`. Commit scoped implementation/design and report separately per `AGENTS.md`; push only when authorized. Stop after reporting this milestone. Do not start the next prompt or change owner-review status to accepted.
