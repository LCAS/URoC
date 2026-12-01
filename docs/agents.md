# AI agents

URoC is designed to be worked on with AI coding agents as well as by people. The data is small, explicit files, and every rule that matters is checked by CI.

## Instruction files

| File | Read by | Content |
|---|---|---|
| `AGENTS.md` | Codex, Copilot and other agents that support the AGENTS.md convention; people | Canonical instructions: core rules, repository map, item fields, common tasks, commands |
| `CLAUDE.md` | Claude Code | Imports `AGENTS.md`, adds Claude-specific notes and a synced copy of the core rules |
| `.github/copilot-instructions.md` | GitHub Copilot | Summary and a synced copy of the core rules |
| `.github/instructions/*.instructions.md` | GitHub Copilot, for matching paths | Specific guidance for items and for mappings |
| `.claude/commands/*.md` | Claude Code slash commands | `/new-item`, `/review-item`, `/map-programme`, `/check`, `/sync-agent-docs` |

## How they stay up to date

- The core rules are written once, in `AGENTS.md`, between `SHARED:core-rules` markers. `make generate` copies them into `CLAUDE.md` and `.github/copilot-instructions.md`.
- The repository map, item field table and command table in `AGENTS.md` are generated from the folder READMEs, the item schema and the Makefile.
- `make validate` checks every path, `make` target and `uroc` command mentioned in the instruction files and documentation, and fails if any no longer exists.
- `make check-generated` fails if any copy or generated section is stale, and CI regenerates it automatically for branches in this repository.

## Guidance for using agents

- Ask agents to work from an issue. Review their pull requests like any other: CI checks structure, and people judge content.
- Agents must not invent framework codes, real programme details or workshop outcomes. The core rules say so explicitly.
