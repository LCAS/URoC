# Tools

`uroc` is the command-line tool that keeps the repository consistent. It is a small Python package in `tools/uroc/`, with tests in `tools/tests/`. Install it with `make setup`, which uses a local `.venv`, or with `pip install -e .` inside a virtual environment of your own.

| Module | Purpose |
|---|---|
| `tools/uroc/model.py` | Loads all data files into one in-memory model |
| `tools/uroc/validate.py` | Every consistency check (see below) |
| `tools/uroc/generate.py` | Generated tables, Mermaid diagrams, the concept map and the synced agent rules |
| `tools/uroc/programme.py` | Programme coverage reports and framework evidence matrices |
| `tools/uroc/profiles.py` | Job profile reports, programme fit and item demand |
| `tools/uroc/render.py` | Markdown, HTML and PDF reports; staging of the documentation site |
| `tools/uroc/cli.py` | The `uroc` command-line interface |

## Commands

| Command | What it does |
|---|---|
| `uroc validate [--strict]` | Runs all checks; exits 1 on errors (or warnings with `--strict`) |
| `uroc generate [--check]` | Updates generated content, or reports stale files |
| `uroc programme [FILES] [--out DIR]` | Coverage and evidence-matrix reports |
| `uroc profile [FILES] [--out DIR]` | Job profile reports with programme fit |
| `uroc report [--out DIR] [--no-pdf]` | BoK and programme reports as Markdown, HTML and PDF |
| `uroc site [--out DIR]` | Stages Markdown for the MkDocs website |
| `uroc stats` | Summary statistics |

## What `uroc validate` checks

- **Schemas:** every YAML file against `schema/`.
- **Knowledge Areas:**
  - each registered area has a folder, a README with the required headings and generated markers, and an `items/` folder;
  - every folder is registered.
- **Items:**
  - the file name, id prefix, `ka` and folder agree, and ids are unique;
  - `requires`, `related` and `replaced_by` point to existing items;
  - there are no prerequisite cycles;
  - concepts are known;
  - deprecation rules are followed;
  - Core items in Extended areas, and released items with no mappings, produce warnings.
- **Concepts:** `broader` references exist; unused concepts produce warnings.
- **Crosswalks:**
  - the framework exists, and items and outcome codes exist;
  - strength values are valid;
  - there are no duplicate pairs.
- **Programmes:** item ids and coverage levels are valid, module codes are unique, and frameworks exist.
- **Job profiles:** ids are unique and match file names; needed items exist; validated profiles are not fictional and have at least two employers consulted; standards exist as frameworks.
- **Labs:** ids are unique, covered items exist, and piloted or published labs have a repository URL.
- **READMEs:** every area listed in `tools/uroc/validate.py` has a README.
- **Documentation references:** paths, `make` targets and `uroc` commands mentioned in `AGENTS.md`, `CLAUDE.md`, Copilot instructions, Claude commands, READMEs and `docs/` exist.

When run in GitHub Actions, findings are printed as annotations on the changed files.

## Adding a check

1. Add a function to `validate.py` that returns a list of `Finding`s, and call it from `run_all`.
2. Write the message so that it tells the contributor how to fix the problem.
3. Add a test in `tools/tests/` that builds a broken copy of the repository and asserts that the check fires.
