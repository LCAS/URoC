---
description: Bring agent instructions and READMEs up to date after structural changes
---

1. Compare the repository with `AGENTS.md`: folders, Makefile targets, `uroc` commands, workflows and file formats.
2. Update the hand-written parts of `AGENTS.md`, the affected area READMEs and `docs/` so they describe the repository as it is. Edit rules only between the `SHARED:core-rules` markers in `AGENTS.md`, never in `CLAUDE.md` or `.github/copilot-instructions.md`.
3. Run `make generate` to refresh the generated sections and copies, then `make check`.
4. List what changed.
