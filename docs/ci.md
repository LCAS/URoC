# Continuous integration

All workflows are in `.github/workflows/`. They call the same `make` targets you can run locally.

| Workflow | Trigger | What it does |
|---|---|---|
| `ci.yml` | Every pull request and push to `main` | `make validate`, `make check-generated` and `make test`. Findings appear as annotations on the changed lines. For pull requests from this repository, stale generated content is regenerated and committed automatically |
| `programme-report.yml` | Pull requests that change `mappings/`, `profiles/` or `bok/` | Builds the programme reports and posts them, including the fit to each job profile, as a single, updated pull request comment |
| `report.yml` | Pull requests that change content, pushes to `main`, manual | Builds the BoK and programme reports as PDF and uploads them as an artefact |
| `docs.yml` | Pull requests, pushes to `main` | Builds the website with `make site`; deploys it to GitHub Pages from `main` |
| `links.yml` | Weekly, manual | Checks external links in Markdown and YAML; opens an issue listing broken links |
| `triage.yml` | New issues | Labels issues with `ka:<code>` for every item id mentioned, and comments on unknown ids |
| `labels.yml` | Changes to `.github/labels.yml` | Keeps the repository labels in sync with `.github/labels.yml` |
| `vscode-extension.yml` | Pull requests and pushes that change `tooling/vscode-uroc/`, `schema/` or the `uroc` tool | Type-checks and unit-tests the extension, runs its integration tests in a real VS Code under a virtual display, and uploads the `.vsix` package as an artefact |
| `release.yml` | Tags `v*` | Checks the tag against `VERSION`, builds the PDF and the VS Code extension, and creates a GitHub release with both |

## Automatic regeneration

When a pull request from a branch in this repository changes data but not the generated content, `ci.yml` runs `make generate` and pushes a commit to the branch.

Commits pushed with the default `GITHUB_TOKEN` do not start new workflow runs. To get checks on the regenerated commit, add a repository secret `UROC_BOT_TOKEN`: a fine-grained token with contents write access to this repository. Without it, push any further commit, or re-run the checks.

Pull requests from forks cannot be pushed to. For those, CI fails with instructions to run `make generate`.

## Permissions

Workflows request the minimum permissions they need. GitHub Pages must be enabled with "GitHub Actions" as the source for `docs.yml` to deploy. For a private repository, Pages needs a suitable GitHub plan.
