# SYS: Systems thinking and architecture

Requirements and operational context; trade-offs across mechanical, electrical, software and human factors; architecture, interfaces and contracts; hazard analysis and safety cases; verification and validation; integration and field trials.

## Scope

- **Group:** industry-gap
- **Tier:** Core
- Out of scope: detailed mechanical or electronic design (HW), formal methods beyond awareness level.

Items for this Knowledge Area live in `bok/SYS/items/`, one YAML file per item, named after its id (for example `SYS-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:SYS`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- Should safe and secure physical systems become its own Knowledge Area, or stay within SYS and PRO? (2026 workshop)

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [SYS-1.1](items/SYS-1.1.yaml) | Requirements and operational context | core | draft | - | requirements, operational-context | ahep4, st1317 |
| [SYS-2.1](items/SYS-2.1.yaml) | System architecture and interfaces | core | draft | SYS-1.1 | architecture, interfaces, middleware | ahep4, cs2023, st1317 |
| [SYS-4.1](items/SYS-4.1.yaml) | Hazard analysis and the hazard log | core | draft | SYS-2.1 | hazard-analysis, functional-safety, security-by-design | ahep4, cs2023, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  SYS_1_1["SYS-1.1<br/>Requirements and operational context"]:::core
  SYS_2_1["SYS-2.1<br/>System architecture and interfaces"]:::core
  SYS_4_1["SYS-4.1<br/>Hazard analysis and the hazard log"]:::core
  SYS_1_1 --> SYS_2_1
  SYS_2_1 --> SYS_4_1
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
