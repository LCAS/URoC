# SIM: Simulation and digital twins

Physics simulation and the limits of sensor models, the sim-to-real gap, scenario-based and regression testing in simulation, software- and hardware-in-the-loop testing, and digital twins fed by real system data.

## Scope

- **Group:** industry-gap
- **Tier:** Core
- Out of scope: writing physics engines. SIM is about using simulation as an engineering instrument.

Items for this Knowledge Area live in `bok/SIM/items/`, one YAML file per item, named after its id (for example `SIM-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:SIM`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- Which low-cost reference robots should have shared simulation models? (2026 workshop)

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [SIM-1.1](items/SIM-1.1.yaml) | Physics simulation and sensor models | core | draft | KIN-1.1 | physics-simulation, sensor-models | ahep4, cs2023, st1317 |
| [SIM-2.3](items/SIM-2.3.yaml) | Sim-to-real validation | core | draft | SIM-1.1, SWE-3.2 | sim-to-real, physics-simulation, hardware-in-the-loop | ahep4, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  SIM_1_1["SIM-1.1<br/>Physics simulation and sensor models"]:::core
  SIM_2_3["SIM-2.3<br/>Sim-to-real validation"]:::core
  KIN_1_1 --> SIM_1_1
  SIM_1_1 --> SIM_2_3
  SWE_3_2 --> SIM_2_3
  KIN_1_1(["KIN-1.1<br/>Coordinate frames and transforms"]):::external
  SWE_3_2(["SWE-3.2<br/>Testing robot software"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
