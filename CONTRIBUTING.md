# Contributing to URoC

Thank you for helping. You do not need to know Git to contribute. Most input starts as an issue form, and maintainers turn it into changes.

## Ways to contribute

| You want to | Do this |
|---|---|
| Comment on, question or improve an item | Issue form "Comment on an item" (give the item id, e.g. `SWE-3.2`) |
| Propose a new item | Issue form "Propose a new item", or a pull request adding `bok/<KA>/items/<ID>.yaml` |
| Correct a mapping to AHEP4, CS2023 or another framework | Issue form "Mapping correction", or a pull request to `mappings/crosswalks/` |
| Map your programme | Pull request adding `mappings/programmes/<institution>-<programme>.yaml` (see `docs/mapping-a-programme.md`) |
| Propose or build an open lab | Issue form "Lab proposal" (see `labs/README.md`) |
| Contribute to scoping | Issue form "Position paper", or a pull request to `scope/position-papers/` |
| Discuss an open question | GitHub Discussions |

## Making a change with Git

1. Open or pick an issue that describes the change.
2. Create a branch named `task/<issue number>-<short-slug>`. Use `feature/` or `fix/` where that fits better.
3. Make your change in the data files, then run:
   ```bash
   make setup       # first time only
   make generate    # refresh generated tables and diagrams
   make check       # validate everything, as CI does
   ```
4. Open a draft pull request early and link the issue (`Closes #<n>`). Mark it ready when checks pass.
5. The maintainer of each Knowledge Area you touched reviews your change (`.github/CODEOWNERS`). Content changes also need one reviewer from the other sector, academia or industry.
6. Pull requests are squash-merged into `main`.

If you cannot run the tools, open the pull request anyway: CI runs the same checks and tells you what to fix. Maintainers can also run `make generate` for you.

## Style

- British English, plain and concise. No em dashes.
- Explain acronyms on first use in documents.
- Outcomes start with "The graduate can" and name no tools; tools go in `reference_implementation`.
- See `docs/writing-items.md` for the full guide.

## Licences and sign-off

By contributing you agree that curriculum content is published under CC BY 4.0 and code under Apache-2.0. Please sign off your commits (`git commit -s`) to confirm you have the right to contribute them, following the [Developer Certificate of Origin](https://developercertificate.org/).

## Conduct

Everyone taking part follows `CODE_OF_CONDUCT.md`.
