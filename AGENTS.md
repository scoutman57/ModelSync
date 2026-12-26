# ModelSync — agent development instructions

Applies to the entire repository. The owner assigns one milestone at a time.

## Read before acting

1. Read this file, `PROJECT_PLAN.md`, `AGENT_PROMPTS.md`, `README.md`, `CHANGELOG.md`, `ROADMAP.md`, and the exact task prompt named by the owner.
2. Read completion reports and approved designs for that task's dependencies. Inspect current code and tests, do not rely on stale assumptions.
3. Run `git status --short`, `git branch --show-current`, `git rev-parse HEAD`, and inspect recent log. Record baseline in report. Never overwrite, stash, reset or discard unrelated changes. If they block the task, stop and report.
4. Confirm task prerequisites and scope. A design-only prompt authorizes documentation, not implementation. Do not proceed into subsequent milestones without owner direction.

## Implementation and safety

- Keep Python 3.9+ compatibility until owner approves a change; core sync should remain standard-library based. Keep existing CLI and shell integration compatible. Use optional dependencies for advanced features.
- Keep provider operations separate from Codex catalog reconciliation; preserve native model definitions and visibility. Never modify Codex authentication, global endpoint, plugins or MCP settings. Treat catalog visibility, inference routing and agent tool support as independent checks.
- Never commit live catalogs, backup contents, tokens, credentials, model weights, personal paths, or generated build files. No secret logging. Do not run untrusted model repository code or install unreviewed software by default.
- Tests must use mock HTTP/subprocesses and temporary catalogs/model files. No live model pull, deletion, conversion, scheduled job installation, real backup purge/restore, or writes to the owner's real catalog during development tests. Obtain separate authorization for any such manual smoke test.
- Handle destructive operations explicitly, avoid shell interpolation, preserve user data on failure, validate files and paths, and use safe atomic writes where applicable. `--dry-run` must not perform mutations. Document partial success and recovery.
- Verify current provider/tool interfaces before depending on them. Do not invent endpoints or promise unsupported formats. Document unknowns and limitations.

## Completion protocol

- Run targeted tests and `python3 -m unittest discover -s tests -v` (unless the task is design-only; explain what was not run). Record exact commands, counts and results. Inspect `git diff --check` and the scoped diff. Never report a test you did not run as passed.
- Update documentation and changelog draft where applicable. Only check off work in `PROJECT_PLAN.md` when acceptance criteria are actually met; mark partial/blockers explicitly. Owner review is separate from agent completion.
- Stage only task-related files. Commit the implementation or design with the task ID; record the full commit SHA. If no implementation changes are appropriate, report that explicitly rather than creating an artificial commit.
- Save the completion report at the exact path in the prompt, using `development/REPORT_TEMPLATE.md`. Commit the report and any plan status updates separately so the report can cite the implementation/design SHA. Do not try to include the report's own commit SHA inside itself. If a commit cannot be made, record the reason and the uncommitted state.
- Push normally only when authorized (the owner can include “commit and push” in the task instruction). No force pushes, history rewriting, or tag moves. Report push status and final HEAD in the final response. If working on a branch, do not merge without owner direction.
- Stop after the assigned milestone and its completion report. Never start the next milestone automatically. Do not mark owner acceptance yourself.
