# AGENTS.md

Instructions for AI coding agents (Claude Code, GitHub Copilot, Codex and others) and for people working in this repository. This file is the single source of truth: `CLAUDE.md` and `.github/copilot-instructions.md` import or copy from it, and CI fails if they drift apart.

## What this repository is

URoC, the UK Robotics Curriculum, is an open, versioned reference curriculum (Body of Knowledge, BoK) for undergraduate robotic systems education in the UK. It is built by a community of universities and employers, following the process that took CyBOK from public scoping to NCSC-certified degrees. Content is data (YAML and CSV). Tables, diagrams, reports and the website are generated from it by the `uroc` tool in `tools/uroc/`.

<!-- BEGIN SHARED:core-rules -->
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
<!-- END SHARED:core-rules -->

## Repository map

<!-- BEGIN GENERATED:repo-map -->
| Path | Purpose |
|---|---|
| `bok/` | The Body of Knowledge (BoK) is the content of URoC: what a graduate of an undergraduate robotic systems programme should be able to do. |
| `docs/` | Hand-written guides for contributors, maintainers and programme teams. |
| `labs/` | Open labs put the Body of Knowledge into practice: each one is a ready-to-teach exercise with a brief, a starter repository, a reproducible environment, automated checks and a marking rubric. |
| `mappings/` | Mappings connect the Body of Knowledge to the frameworks universities are accredited against, and to real programmes. |
| `patterns/` | Patterns describe how to teach parts of the Body of Knowledge at scale, as distinct from what to teach. |
| `profiles/` | Job profiles describe roles that robotics graduates and technicians go into, in terms of Body of Knowledge items and the depth each role needs. |
| `schema/` | JSON Schemas (draft 2020-12) that define every data file in the repository. |
| `scope/` | This folder is the evidence trail for why the Body of Knowledge looks the way it does. |
| `tooling/` | Editor and authoring tools that make it easier to write URoC content. |
| `tools/` | `uroc` is the command-line tool that keeps the repository consistent. |
| `.github/` | GitHub Actions workflows that check, generate, report on and publish the Body of Knowledge, documented in detail in `docs/ci.md`. |
| `.claude/` | Project configuration for Claude Code. |
<!-- END GENERATED:repo-map -->

## How the pieces link together

```mermaid
flowchart LR
  KA["bok/knowledge-areas.yaml"] --> I["bok/KA/items/ID.yaml"]
  CO["bok/concepts.yaml"] --> I
  I -- requires --> I
  I --> X["mappings/crosswalks/bok-FW.csv"]
  F["mappings/frameworks/FW.yaml"] --> X
  I --> P["mappings/programmes/*.yaml"]
  IN["mappings/institutions.yaml"] --> P
  I --> L["labs/registry.yaml"]
  I --> JP["profiles/*.yaml"]
  JP --> R
  X --> R["reports, matrices, PDF, website"]
  P --> R
  I --> R
```

- An item belongs to exactly one Knowledge Area: its id prefix, its `ka` field and its folder must agree.
- `requires` links items across Knowledge Areas and must not form cycles. `concepts` links items through shared ideas.
- A programme mapping belongs to exactly one institution in `mappings/institutions.yaml`, referred to by id. Its file name starts with that id.
- Crosswalks, programme mappings, job profiles and labs refer to items by id. Validation fails if an id does not exist.

## Item fields

Generated from `schema/item.schema.json`.

<!-- BEGIN GENERATED:item-fields -->
| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Stable identifier <KA>-<major>.<minor>, e.g. SWE-3.2. Never reused or renumbered. |
| `title` | yes | Short title, sentence case. |
| `ka` | yes | Knowledge Area code; must match the folder and the id prefix. |
| `tier` | yes | core: every robotic systems graduate; extended: programmes choose depth. |
| `status` | yes | Lifecycle state; see docs/review-and-release.md. |
| `since` | yes | BoK version in which the item first appeared, e.g. 0.1. |
| `outcome` | yes | Learning outcome starting 'The graduate can ...', tool-independent. |
| `evidenced_by` | yes | What a student produces that shows the outcome is met. |
| `concepts` | yes | Concept ids from bok/concepts.yaml; link items across Knowledge Areas. |
| `indicative_content` | no | Topics a module would typically cover. |
| `reference_implementation` | no | Current tools used to teach it (e.g. ROS 2 packages); reviewed every release, never part of the outcome. |
| `example_assessment` | no | One concrete assessment that would evidence the outcome. |
| `requires` | no | Prerequisite items (any Knowledge Area). Must not form cycles. |
| `related` | no | Related items that are not prerequisites. |
| `replaced_by` | no | Only for deprecated items: what replaces them. |
| `deprecation_note` | no | Only for deprecated items without a replacement: why it was removed. |
| `notes` | no | Editorial notes for maintainers; not shown as part of the outcome. |
<!-- END GENERATED:item-fields -->

A complete example is `bok/SWE/items/SWE-3.2.yaml`.

## Common tasks

**Add an item.**
1. Check `bok/<KA>/README.md` for existing items and choose the next free id in the right major group.
2. Create `bok/<KA>/items/<ID>.yaml`, starting from a similar item.
3. Fill `concepts` from `bok/concepts.yaml` and `requires` with existing ids.
4. Add crosswalk rows in `mappings/crosswalks/` if you can justify them.
5. Run `make generate` and `make check`.

**Change an item.**
- Edit the YAML.
- If the change alters the meaning of the outcome, explain why in the pull request and record it in `CHANGELOG.md` under "Unreleased".
- Check that crosswalk rows for the item still hold.

**Retire an item.** Set `status: deprecated` and `replaced_by: [<new ids>]` (or `deprecation_note`). Keep the file. Update items that `require` it.

**Add a concept.** Add an entry to `bok/concepts.yaml`, with a kebab-case id, a name and a definition of at least one sentence, plus optional `broader`. Unused concepts produce a warning.

**Map a programme.** Add the institution to `mappings/institutions.yaml` if it is not there yet. Copy `mappings/programmes/_template.yaml` to `mappings/programmes/<institution id>-<programme>.yaml`, set `institution` to the id and `url` to the public programme page, fill in the modules (set `compulsory: false` on optional ones) and run `make programme-reports`. See `docs/mapping-a-programme.md`.

**Add a job profile.**
1. Copy `profiles/_template.yaml` to `profiles/profile-<role>.yaml`.
2. List the items the role needs, each with a depth (aware, apply or lead), and put tools in `current_tools`.
3. Record the evidence. Use `endorsed_by` only with consent, and never mark a fictional profile as validated.
4. Run `make generate` and `make check`.

See `docs/job-profiles.md`.

**Register a lab.** Add an entry to `labs/registry.yaml`. See `labs/README.md` for the lab checklist.

**Add a framework.**
1. Create `mappings/frameworks/<id>.yaml` with the official codes and `verified: false`.
2. Add `mappings/crosswalks/bok-<id>.csv`.
3. Mention it in `mappings/frameworks/README.md`.

**Add a Knowledge Area.** This is a steering group decision. Add it to `bok/knowledge-areas.yaml`, then create `bok/<KA>/README.md` (copy another and keep its headings and markers) and `bok/<KA>/items/`.

**Work in VS Code.**
- Open the repository and run the task "URoC: build and install VS Code extension", or `make extension-install`.
- The extension gives schema validation, completion of item ids, concepts and outcome codes, hover, go to definition, `uroc validate` findings on save, build commands and an item browser.
- See `tooling/vscode-uroc/README.md`.

**Change the VS Code extension.**
- Source is in `tooling/vscode-uroc/src/`. Keep data-model logic in `src/core/`, which has no VS Code imports, and add unit tests in `src/test/unit/`.
- Run `make extension-test`, and the integration tests described in the extension README.
- New commands or settings go in `tooling/vscode-uroc/package.json` and its README.

**Change the tooling.**
- Code is in `tools/uroc/` and tests are in `tools/tests/`. The VS Code extension reads `uroc validate --format json`, so keep that output stable.
- Add a test for every new check.
- Keep check messages actionable: say what is wrong and how to fix it.

## Commands

Generated from the `Makefile`. Set up once with `make setup`, which creates `.venv`, installs the tools and Mermaid, and downloads Chromium for PDFs. Never install packages globally.

<!-- BEGIN GENERATED:commands -->
| Command | What it does |
|---|---|
| `make help` | List the available commands |
| `make setup` | Create .venv, install the tools, Mermaid and Chromium for PDFs |
| `make validate` | Check schemas, ids, references, cycles, crosswalks, READMEs and docs |
| `make generate` | Update generated tables, Mermaid diagrams and synced agent rules |
| `make check-generated` | Fail if generated content is out of date |
| `make test` | Run the tooling tests |
| `make check` | Everything CI checks on a pull request |
| `make programme-reports` | Coverage and evidence-matrix reports for every programme mapping |
| `make profile-reports` | Needs and programme fit for every job profile |
| `make report` | Build the BoK and programme reports as Markdown, HTML and PDF in build/report |
| `make report-html` | Same as report, without PDF rendering |
| `make site` | Build the documentation website into build/site |
| `make serve` | Preview the documentation website locally |
| `make extension` | Build the VS Code extension into build/uroc-<version>.vsix |
| `make extension-install` | Build the VS Code extension and install it with the code command |
| `make extension-test` | Unit tests of the VS Code extension |
| `make clean` | Remove build outputs |
<!-- END GENERATED:commands -->

The underlying CLI is `python -m uroc` (installed as `uroc`). Its commands are: `uroc validate`, `uroc generate`, `uroc programme`, `uroc profile`, `uroc report`, `uroc site` and `uroc stats`.

## What CI checks

See `docs/ci.md` for the full list. In short, a pull request must pass `make check`:
- schemas;
- ids, references, cycles and concepts;
- crosswalks, programmes and labs;
- a README in every area, and docs references;
- generated content being up to date;
- tests.

Pull requests that change programme mappings or job profiles get a coverage and fit report as a comment. Pull requests that change content get a PDF report as an artefact.

## Keeping these instructions up to date

- `AGENTS.md` is canonical. The block between the `SHARED:core-rules` markers is copied into `CLAUDE.md` and `.github/copilot-instructions.md` by `make generate`.
- The repository map, item fields and command table above are generated from the folder READMEs, the item schema and the Makefile.
- `make validate` fails if any of these files mentions a path, `make` target or `uroc` command that does not exist.
- So when the repository changes, either the instructions update themselves or CI tells you what to fix.
