# HW: Hardware and embedded systems

Embedded systems, actuators, power and mechatronic integration.

## Scope

- **Group:** classical
- **Tier:** Core introduction, Extended depth

Items for this Knowledge Area live in `bok/HW/items/`, one YAML file per item, named after its id (for example `HW-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:HW`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- None recorded yet. Open a Discussion to raise one.

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [HW-1.1](items/HW-1.1.yaml) | Selecting sensors, actuators, components and materials | core | draft | SYS-1.1 | component-selection, requirements | ahep4, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  HW_1_1["HW-1.1<br/>Selecting sensors, actuators, components and materials"]:::core
  SYS_1_1 --> HW_1_1
  SYS_1_1(["SYS-1.1<br/>Requirements and operational context"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
