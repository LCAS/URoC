# SWE: Professional robotics software development

Version control and review, build systems and packaging, reproducible environments, testing robot software, continuous integration, observability and debugging of distributed systems, production-quality code in a codebase the student did not write.

## Scope

- **Group:** industry-gap
- **Tier:** Core
- Out of scope: general programming fundamentals, which programmes teach before SWE; algorithms courses.

Items for this Knowledge Area live in `bok/SWE/items/`, one YAML file per item, named after its id (for example `SWE-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:SWE`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- How much C++ versus Python should the Core require?

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [SWE-1.1](items/SWE-1.1.yaml) | Version control and code review | core | draft | - | version-control, code-review | ahep4, cs2023, st1317 |
| [SWE-2.1](items/SWE-2.1.yaml) | Build, packaging and reproducible environments | core | draft | SWE-1.1 | build-systems, reproducible-environments | ahep4, cs2023 |
| [SWE-3.2](items/SWE-3.2.yaml) | Testing robot software | core | draft | SWE-2.1 | testing, regression-testing, continuous-integration | ahep4, cs2023, st1317 |
| [SWE-4.1](items/SWE-4.1.yaml) | Contributing to an existing codebase | core | draft | SWE-3.2, SYS-2.1 | code-review, observability, interfaces | ahep4, cs2023, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  SWE_1_1["SWE-1.1<br/>Version control and code review"]:::core
  SWE_2_1["SWE-2.1<br/>Build, packaging and reproducible environments"]:::core
  SWE_3_2["SWE-3.2<br/>Testing robot software"]:::core
  SWE_4_1["SWE-4.1<br/>Contributing to an existing codebase"]:::core
  SWE_1_1 --> SWE_2_1
  SWE_2_1 --> SWE_3_2
  SWE_3_2 --> SWE_4_1
  SYS_2_1 --> SWE_4_1
  SYS_2_1(["SYS-2.1<br/>System architecture and interfaces"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
