# Getting started

## Without Git

1. Browse the Body of Knowledge on the website or in `bok/` on GitHub.
2. To comment on an item, open an issue with the **Comment on an item** form and give the item id (for example `SWE-3.2`). The issue is labelled for that Knowledge Area automatically and its maintainer will respond.
3. Other forms: **Propose a new item**, **Mapping correction**, **Lab proposal**, **Position paper**.
4. For open-ended questions, use GitHub Discussions.

## With Git

```bash
git clone https://github.com/LCAS/URoC.git
cd URoC
make setup        # .venv with the tools, Mermaid and Chromium (needs Python 3.10+ and Node 20+)
make check        # should pass on a fresh clone
```

Then:
1. Create a branch for your issue, for example `task/12-add-per-items`.
2. Edit or add data files.
3. Run `make generate`, then `make check`.
4. Open a draft pull request that links the issue.

A useful first exercise is to read `bok/SWE/items/SWE-3.2.yaml`, the README of `bok/SWE/` and its generated diagram, then run `make programme-reports` and open the report for the fictional programme in `build/programmes/`.

## Editors

VS Code picks up the schemas from `.vscode/settings.json` (install the recommended YAML extension), so you get autocompletion and errors while you type. Every data file also starts with a `yaml-language-server` comment, which other editors understand.
