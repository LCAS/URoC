# PRO: Professional practice

Ethics, regulation, cyber-security of robots, sustainability, teamwork and communication, threaded through every Knowledge Area.

## Scope

- **Group:** cross-cutting
- **Tier:** Core
- PRO is threaded through all other Knowledge Areas; items here are the explicit, assessable parts.

Items for this Knowledge Area live in `bok/PRO/items/`, one YAML file per item, named after its id (for example `PRO-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:PRO`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- None recorded yet. Open a Discussion to raise one.

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [PRO-1.1](items/PRO-1.1.yaml) | Ethics and accountability in AI-assisted engineering | core | draft | - | ethics, accountability | ahep4, cs2023, st1317 |
| [PRO-1.2](items/PRO-1.2.yaml) | Sustainability and lifecycle impact of robotic systems | core | draft | SYS-1.1 | sustainability, ethics | ahep4, st1317 |
| [PRO-1.3](items/PRO-1.3.yaml) | Inclusive design of robotic systems | core | draft | SYS-1.1 | inclusive-design, requirements | ahep4, st1317 |
| [PRO-2.1](items/PRO-2.1.yaml) | Communicating with technical and non-technical audiences | core | draft | - | technical-communication | ahep4, st1317 |
| [PRO-2.2](items/PRO-2.2.yaml) | Critical evaluation of technical sources | core | draft | - | critical-appraisal, verification | ahep4, st1317 |
| [PRO-2.3](items/PRO-2.3.yaml) | Planning and recording professional development | core | draft | - | professional-development | ahep4, st1317 |
| [PRO-3.1](items/PRO-3.1.yaml) | Project management and commercial context | core | draft | SYS-1.1 | project-management | ahep4, st1317 |
| [PRO-3.2](items/PRO-3.2.yaml) | Regulation, standards and intellectual property | core | draft | SYS-4.1 | regulation-and-standards, functional-safety | ahep4, st1317 |
| [PRO-3.3](items/PRO-3.3.yaml) | Quality management and continuous improvement | core | draft | SWE-3.2 | quality-management, reliability-metrics | ahep4, st1317 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  PRO_1_1["PRO-1.1<br/>Ethics and accountability in AI-assisted engineering"]:::core
  PRO_1_2["PRO-1.2<br/>Sustainability and lifecycle impact of robotic systems"]:::core
  PRO_1_3["PRO-1.3<br/>Inclusive design of robotic systems"]:::core
  PRO_2_1["PRO-2.1<br/>Communicating with technical and non-technical audiences"]:::core
  PRO_2_2["PRO-2.2<br/>Critical evaluation of technical sources"]:::core
  PRO_2_3["PRO-2.3<br/>Planning and recording professional development"]:::core
  PRO_3_1["PRO-3.1<br/>Project management and commercial context"]:::core
  PRO_3_2["PRO-3.2<br/>Regulation, standards and intellectual property"]:::core
  PRO_3_3["PRO-3.3<br/>Quality management and continuous improvement"]:::core
  SYS_1_1 --> PRO_1_2
  SYS_1_1 --> PRO_1_3
  SYS_1_1 --> PRO_3_1
  SYS_4_1 --> PRO_3_2
  SWE_3_2 --> PRO_3_3
  SWE_3_2(["SWE-3.2<br/>Testing robot software"]):::external
  SYS_1_1(["SYS-1.1<br/>Requirements and operational context"]):::external
  SYS_4_1(["SYS-4.1<br/>Hazard analysis and the hazard log"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
