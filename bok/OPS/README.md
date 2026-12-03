# OPS: Deployment, operations and reliability

Field deployment, fleet monitoring and updates, reliability metrics, incident analysis, networking and edge compute.

## Scope

- **Group:** industry-gap
- **Tier:** Extended
- Out of scope: IT operations unrelated to robots.

Items for this Knowledge Area live in `bok/OPS/items/`, one YAML file per item, named after its id (for example `OPS-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:OPS`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- Should OPS be Core for programmes with an industry placement?

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [OPS-1.1](items/OPS-1.1.yaml) | Field trials and incident reporting | extended | draft | SIM-2.3, SYS-4.1 | field-trials, reliability-metrics, observability | ahep4, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  OPS_1_1["OPS-1.1<br/>Field trials and incident reporting"]:::extended
  SIM_2_3 --> OPS_1_1
  SYS_4_1 --> OPS_1_1
  SIM_2_3(["SIM-2.3<br/>Sim-to-real validation"]):::external
  SYS_4_1(["SYS-4.1<br/>Hazard analysis and the hazard log"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
