# Workflows

GitHub Actions workflows that check, generate, report on and publish the Body of Knowledge, documented in detail in `docs/ci.md`. Every workflow calls `make` targets, so anything CI does can be reproduced locally.

| File | Purpose |
|---|---|
| `ci.yml` | Validation, generated-content check (with automatic regeneration) and tests |
| `programme-report.yml` | Coverage report comment on pull requests that change mappings |
| `report.yml` | PDF report artefact |
| `docs.yml` | Documentation website build and GitHub Pages deployment |
| `links.yml` | Weekly external link check |
| `triage.yml` | Labels new issues by Knowledge Area |
| `labels.yml` | Syncs repository labels from `.github/labels.yml` |
| `vscode-extension.yml` | Tests and packages the VS Code extension in `tooling/vscode-uroc/` |
| `release.yml` | Builds release assets for `v*` tags |
