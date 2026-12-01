# CLAUDE.md

@AGENTS.md

The full instructions are in `AGENTS.md`, imported above. This file adds Claude Code specifics.

## Claude Code specifics

- Slash commands for common tasks are in `.claude/commands/`: `/new-item`, `/review-item`, `/map-programme`, `/check` and `/sync-agent-docs`.
- Before finishing any change, run `make check`. If it reports stale generated content, run `make generate` and include the result.
- Prefer editing data files over code. If a request needs a tooling change, add or update a test in `tools/tests/`.
- Use the local virtual environment (`make setup` creates `.venv`). Never install Python packages globally.

## Core rules (copied from AGENTS.md)

<!-- BEGIN GENERATED:core-rules -->
### Core rules

1. **Data is the source of truth.** Edit YAML and CSV under `bok/`, `mappings/` and `labs/`. Never edit text between `BEGIN GENERATED` and `END GENERATED` markers, or files starting with `GENERATED FILE`. Run `make generate` instead.
2. **Run `make check` before proposing a change.** It runs the same validation, generated-content check and tests as CI.
3. **Item ids are permanent.** Never renumber, rename or reuse an id such as `SWE-3.2`. To retire an item, set `status: deprecated` and `replaced_by`. The file name must equal the id.
4. **Outcomes are tool-independent.** Start each outcome with "The graduate can". Name tools only in `reference_implementation`. Every item lists `concepts` from `bok/concepts.yaml`; add a concept only if no existing one fits.
5. **Mappings live only in `mappings/crosswalks/`; job needs live only in `profiles/`.** Never invent framework outcome codes; copy them from the official source. Paraphrased framework text stays `verified: false`.
6. **No real institution or company data without consent.** Worked examples are fictional and marked `fictional: true`. Do not add details of a real programme, company, institution or person unless its owner contributes them, and name organisations in `endorsed_by` only with recorded consent.
7. **Writing style:** British English, no em dashes (use commas or parentheses), plain and concise. Explain acronyms on first use in documents.
8. **Governance-sensitive files** need steering group approval; say so in the pull request: `schema/`, `bok/knowledge-areas.yaml`, `mappings/coverage-rules.yaml`, `GOVERNANCE.md`, `LICENSE`.
9. **Keep instructions current.** When you add a folder, Makefile target, `uroc` command, workflow or file format, update `AGENTS.md` (and the README of the area) in the same pull request. CI checks that every path, `make` target and `uroc` command mentioned in these files exists.
10. **Workflow:** one issue per change, a branch named `task/<issue>-<slug>` (or `feature/`, `fix/`), a draft pull request opened early, squash merge into `main`.
<!-- END GENERATED:core-rules -->
