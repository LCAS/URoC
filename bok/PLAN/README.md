# PLAN: Planning

Path and motion planning, navigation frameworks.

## Scope

- **Group:** classical
- **Tier:** Core

Items for this Knowledge Area live in `bok/PLAN/items/`, one YAML file per item, named after its id (for example `PLAN-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:PLAN`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- None recorded yet. Open a Discussion to raise one.

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [PLAN-1.1](items/PLAN-1.1.yaml) | Navigation in a known map | core | draft | EST-1.1, SYS-2.1 | path-planning, navigation | ahep4, cs2023, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  PLAN_1_1["PLAN-1.1<br/>Navigation in a known map"]:::core
  EST_1_1 --> PLAN_1_1
  SYS_2_1 --> PLAN_1_1
  EST_1_1(["EST-1.1<br/>Probabilistic localisation"]):::external
  SYS_2_1(["SYS-2.1<br/>System architecture and interfaces"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
