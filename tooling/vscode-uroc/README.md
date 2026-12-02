# URoC extension for Visual Studio Code

This extension helps you write and check the files of URoC, the UK Robotics Curriculum: Body of Knowledge items, concepts, crosswalks, programme mappings, job profiles and the lab registry. It knows the URoC data model, so it can:
- suggest real item ids, concepts and framework codes;
- show what an id means when you hover over it;
- jump to its definition;
- run the repository's checks and builds without leaving the editor.

It activates in any folder that contains `bok/knowledge-areas.yaml`.

## Features

### Schema validation and completion of fields

The extension depends on the [Red Hat YAML extension](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-yaml), which VS Code installs with it. The repository's `.vscode/settings.json` connects every data file to its JSON Schema in `schema/`, so as you type you get:
- completion of field names and allowed values (for example `tier: core | extended`);
- an error underline for anything the schema rejects, such as `tier: essential`;
- field descriptions on hover.

Every data file also starts with a `# yaml-language-server: $schema=...` line, so this works even outside the workspace settings.

### Completion against the data model

Completion offers values from the actual repository content, not just the schema:

| Where | What it suggests |
|---|---|
| Item files: `requires`, `related`, `replaced_by` | Item ids with their titles (never the item itself) |
| Item files: `concepts`; `bok/concepts.yaml`: `broader` | Concept ids from `bok/concepts.yaml`, with definitions |
| Item files: `ka`, `tier`, `status` | Knowledge Area codes and allowed values |
| Programme mappings: keys under `covers` | Item ids; values `taught` or `assessed` |
| Job profiles: keys under `needs` | Item ids; values `aware`, `apply` or `lead` |
| Programme mappings: `accreditation_frameworks` | Framework ids |
| `labs/registry.yaml`: `covers` | Item ids |
| Crosswalks (`mappings/crosswalks/bok-<framework>.csv`) | Column 1: item ids; column 2: that framework's outcome codes; column 3: `primary` or `supporting` |

Completion works in flow lists (`requires: [SWE-3.2, ...]`), in block lists (`- SWE-3.2`) and in CSV columns. It is triggered automatically after `-`, `,`, `[`, `:` or a space, or at any time with Ctrl+Space.

### Hover and go to definition

- **Hover over an item id** anywhere (items, mappings, profiles, crosswalks, labs) to see its title, Knowledge Area, tier, status, outcome, prerequisites and concepts. Unknown ids are flagged.
- **Hover over a concept id** to see its definition. In a crosswalk, hover over an outcome code to see the outcome's title.
- **Go to definition** (F12, or Ctrl or Cmd and click) on an item id opens the item's file; on a concept id it opens `bok/concepts.yaml` at that concept.

### Validation in the Problems panel

When you save a URoC data file, the extension runs `uroc validate` and shows every finding in the Problems panel and as underlines in the files. This is the same check CI runs, and covers:
- unknown ids;
- prerequisite cycles;
- file names that do not match the id;
- unknown concepts or outcome codes;
- missing READMEs;
- broken references in documentation.

The status bar shows a summary; click it to open the Problems panel. Run **URoC: Validate** at any time from the Command Palette or the side bar.

### Local builds

Every repository build is a command, and also a VS Code task (**Terminal > Run Task > uroc**), so output appears in a terminal:

| Command (Command Palette, "URoC: ...") | Runs | Result |
|---|---|---|
| Validate | `uroc validate` | Problems panel |
| Generate tables and diagrams | `uroc generate` | Updated READMEs, diagrams, agent files |
| Run all checks (make check) | `make check` | Same as CI |
| Build programme reports | `make programme-reports` | `build/programmes/` |
| Build job profile reports | `make profile-reports` | `build/profiles/` |
| Build PDF report | `make report` | `build/report/*.pdf` |
| Build documentation website | `make site` | `build/site/` |
| Set up local tools (make setup) | `make setup` | `.venv`, Mermaid, Chromium |

### Item browser

The URoC icon in the activity bar opens three views:
- **Body of Knowledge:** Knowledge Areas with their items, sorted by id. Industry-gap areas have a star. The icons show item status: draft, in review, stable, deprecated. Hover for the outcome; click to open the file.
- **Job profiles:** each profile with the items it needs and the depth.
- **Programme mappings:** each programme, its modules, and the items each module teaches or assesses.

The views refresh automatically when files change. The toolbar of the Body of Knowledge view has buttons for **New item**, **Validate**, **Generate** and **Refresh**.

### New item

**URoC: New Body of Knowledge item** (or the + button in the side bar) asks for:
1. the Knowledge Area;
2. the id, with the next free id suggested;
3. a title.

It then creates `bok/<KA>/items/<ID>.yaml` from a schema-valid template and opens it. Ids are permanent, so the command refuses ids that already exist.

## Installing

### From the repository (recommended for contributors)

Open the repository folder in VS Code, then run the task **URoC: build and install VS Code extension** (Terminal > Run Task). It builds the extension and installs it into your VS Code. The same can be done from a terminal:

```bash
make extension-install
```

This needs Node.js 20 or later and the `code` command on your PATH. In VS Code, run "Shell Command: Install 'code' command in PATH" from the Command Palette if it is missing. **Reload the window afterwards**.

Alternatively, download the `.vsix` file from the latest run of the "VS Code extension" workflow on GitHub (artefact `uroc-vscode-extension`). Then use **Extensions > ... > Install from VSIX**.

### Local tools for validation and builds

Validation and builds use the repository's Python tools. Run **URoC: Set up local tools** once, or `make setup` in a terminal. This creates `.venv` in the repository; the extension finds it automatically. Completion, hover, go to definition and the item browser work without these tools.

## Settings

| Setting | Default | Meaning |
|---|---|---|
| `uroc.pythonPath` | empty | Python with the uroc tools. Empty: the workspace `.venv`, otherwise `python3` |
| `uroc.validateOnSave` | `true` | Validate when a data file is saved, and when the workspace opens |
| `uroc.generateOnSave` | `false` | Also run `uroc generate` on save, so tables and diagrams stay current |

The repository's `.vscode/settings.json` sets these for the workspace.

## Developing the extension

The source is in `tooling/vscode-uroc/src/`:

| Path | Purpose |
|---|---|
| `src/core/` | The data model, completion contexts and finding locations. Pure Node, no VS Code imports, unit-tested |
| `src/providers.ts` | Completion, hover and go to definition |
| `src/runner.ts` | Tasks, Python resolution and validation diagnostics |
| `src/tree.ts` | The side bar views |
| `src/extension.ts` | Activation and wiring |

Commands, run in `tooling/vscode-uroc/`:

```bash
npm ci
npm test                    # compile and run unit tests (node:test)
npm run test:integration    # run the integration tests in a downloaded VS Code (on Linux without a display: xvfb-run -a npm run test:integration)
npm run package             # build ../../build/uroc-<version>.vsix
```

To try changes, open the repository in VS Code and press F5 ("Run URoC extension"). This starts a second VS Code window with the extension loaded from source.

The integration tests open the repository in a real VS Code with the Red Hat YAML extension installed. They check:
- commands are registered and the data model loads;
- completion, hover and go to definition work;
- schema errors appear while typing;
- `uroc validate` findings appear on the right line.

CI runs the unit and integration tests and packages the extension on every pull request that touches `tooling/vscode-uroc/` (workflow `vscode-extension.yml`).
