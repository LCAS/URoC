# URoC: the UK Robotics Curriculum

[![CI](https://github.com/LCAS/URoC/actions/workflows/ci.yml/badge.svg)](https://github.com/LCAS/URoC/actions/workflows/ci.yml)

URoC is an open, versioned reference curriculum (Body of Knowledge) for undergraduate robotic systems education in the UK. It sets out what graduates should be able to do, including what employers ask for and degrees rarely make explicit:
- systems thinking;
- professional software development;
- competent and critical use of AI coding assistants;
- simulation and digital twins.

A lean classical robotics core sits alongside these.

It is **not** a national syllabus. Programmes adopt it voluntarily and map it to the accreditation they already hold (AHEP4 through IET or IMechE, BCS, or the ST1317 apprenticeship standard). The idea and its process come from the [2nd ROSCon UK Education Workshop](https://ros2edu.github.io/) (Edinburgh, October 2026) and from [CyBOK](https://www.cybok.org/), the Cyber Security Body of Knowledge that went from public scoping to national degree certification.

> **Status: early draft (v0.1 in preparation).** The items, crosswalks and the programme mapping in this repository are worked examples to show how URoC works. They have not been agreed by the community yet.

## What is in the repository

| Area | What goes there |
|---|---|
| [`bok/`](bok/README.md) | The Body of Knowledge: 16 Knowledge Areas, one YAML file per item, plus a concept registry |
| [`mappings/`](mappings/README.md) | Frameworks (AHEP4, CS2023, ST1317), crosswalks from items to their outcomes, and programme mappings |
| [`profiles/`](profiles/README.md) | Job profiles informed by employers and recruiters: what roles need, and how programmes fit them |
| [`labs/`](labs/README.md) | Registry of open labs that put items into practice |
| [`patterns/`](patterns/README.md) | Teaching patterns, e.g. project-based learning at scale, sim-to-real with shared robots |
| [`scope/`](scope/README.md) | Public scoping: the scope document, workshop notes, position papers, surveys |
| [`docs/`](docs/README.md) | Guides for contributors, maintainers and programme teams; source of the website |
| [`schema/`](schema/README.md) | JSON Schemas for every data file |
| [`tools/`](tools/README.md) | The `uroc` tool: validation, generated diagrams and tables, reports and PDFs |

## Current content

<!-- BEGIN GENERATED:stats -->
- Version: **0.1.0-draft**
- Knowledge Areas: **16**, items: **25** (core 24, extended 1)
- Status: draft 25, review 0, stable 0, deprecated 0
- Concepts: **41**, frameworks: **3**, crosswalk rows: **129**
- Programme mappings: **2**, job profiles: **2**, labs registered: **2**
<!-- END GENERATED:stats -->

## How to take part

- **Comment on an item:** open an issue with the "Comment on an item" form. No Git needed.
- **Map your programme:** copy `mappings/programmes/_template.yaml` and open a pull request. You get a coverage report and an AHEP4 evidence matrix back as a comment.
- **Maintain a Knowledge Area, write items, or build a lab:** see `CONTRIBUTING.md` and `GOVERNANCE.md`.
- **Using an AI coding agent?** It should read `AGENTS.md` first.

## Working on it locally

```bash
make setup      # creates .venv, installs the tools, Mermaid and Chromium
make check      # everything CI checks
make generate   # refresh generated tables and diagrams after editing data
make report     # PDF of the whole Body of Knowledge in build/report/
```

## Licence

Curriculum content is licensed under [CC BY 4.0](LICENSE). Code, schemas and tooling are licensed under [Apache-2.0](LICENSE-CODE). Please cite the exact version you align with (see `CITATION.cff`).
