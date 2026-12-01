# Tooling

Editor and authoring tools that make it easier to write URoC content. The `uroc` command-line tool, which CI uses, lives in `tools/`. This folder holds tools built on top of it for contributors.

| Folder | What it is |
|---|---|
| `tooling/vscode-uroc/` | VS Code extension: schema validation, completion against the data model, hover and go to definition, `uroc validate` in the Problems panel, local build commands, and an item browser. See `tooling/vscode-uroc/README.md` |

The repository's `.vscode/` folder enables the extension:
- **`settings.json`** connects every data file to its schema and configures the extension.
- **`tasks.json`** has "URoC: build and install VS Code extension" and the main `make` targets.
- **`launch.json`** has "Run URoC extension", to run it from source with F5.

Build and install from a terminal with `make extension-install`, or run the extension's unit tests with `make extension-test`.
