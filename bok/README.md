# Body of Knowledge

The Body of Knowledge (BoK) is the content of URoC: what a graduate of an undergraduate robotic systems programme should be able to do. It is organised into Knowledge Areas (KAs), each a folder here, and each KA holds items, one YAML file per competency.

## How it is organised

- `knowledge-areas.yaml` lists the Knowledge Areas in display order, with their group, tier and maintainers.
- `concepts.yaml` lists the tool-independent concepts items are written around; `concepts.md` is the generated concept map.
- `<KA>/README.md` describes each Knowledge Area. The tables and diagrams in it are generated.
- `<KA>/items/<ID>.yaml` holds one item each, for example `SWE/items/SWE-3.2.yaml`.

Items follow `schema/item.schema.json`. The writing guide is `docs/writing-items.md`.

### Tiers

- **Core:** every robotic systems graduate should achieve it.
- **Extended:** programmes choose their depth, often through specialist pathways.

### Item ids

Ids take the form `<KA>-<major>.<minor>`, for example `SWE-3.2`.
- The major number groups related items within a Knowledge Area; the minor number orders them.
- Ids are stable: they are never renumbered or reused.
- A removed item is marked `deprecated`, with `replaced_by` pointing to its successor.

### Groups

- **Industry-gap:** the five Knowledge Areas that target what employers ask for and degrees rarely make explicit (SYS, SWE, AIE, SIM, OPS).
- **Classical core:** the established robotics content, kept lean.
- **Cross-cutting:** professional practice (PRO), threaded through everything.

## Knowledge Areas

<!-- BEGIN GENERATED:ka-table -->
| Code | Knowledge Area | Group | Tier | Items | Maintainers |
|---|---|---|---|---|---|
| [SYS](SYS/README.md) | Systems thinking and architecture | Industry-gap | core | 3 | _vacant_ |
| [SWE](SWE/README.md) | Professional robotics software development | Industry-gap | core | 4 | _vacant_ |
| [AIE](AIE/README.md) | AI-assisted engineering | Industry-gap | core | 2 | _vacant_ |
| [SIM](SIM/README.md) | Simulation and digital twins | Industry-gap | core | 2 | _vacant_ |
| [OPS](OPS/README.md) | Deployment, operations and reliability | Industry-gap | extended | 1 | _vacant_ |
| [MATH](MATH/README.md) | Mathematics for robotics | Classical core | core | 0 | _vacant_ |
| [KIN](KIN/README.md) | Kinematics and dynamics | Classical core | core | 1 | _vacant_ |
| [CTRL](CTRL/README.md) | Control | Classical core | core | 0 | _vacant_ |
| [PER](PER/README.md) | Perception | Classical core | core | 0 | _vacant_ |
| [EST](EST/README.md) | State estimation | Classical core | core | 1 | _vacant_ |
| [PLAN](PLAN/README.md) | Planning | Classical core | core | 1 | _vacant_ |
| [LRN](LRN/README.md) | Learning for robotics | Classical core | core-intro-extended-depth | 0 | _vacant_ |
| [HW](HW/README.md) | Hardware and embedded systems | Classical core | core-intro-extended-depth | 1 | _vacant_ |
| [MAN](MAN/README.md) | Manipulation | Classical core | extended | 0 | _vacant_ |
| [HRI](HRI/README.md) | Human-robot interaction | Classical core | extended | 0 | _vacant_ |
| [PRO](PRO/README.md) | Professional practice | Cross-cutting | core | 9 | _vacant_ |
<!-- END GENERATED:ka-table -->

## How the Knowledge Areas build on each other

Arrows show prerequisite links between items in different Knowledge Areas; labels count the links.

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart LR
  subgraph industry_gap["Industry-gap"]
    SYS["SYS<br/>Systems thinking and architecture<br/>(3 items)"]
    SWE["SWE<br/>Professional robotics software development<br/>(4 items)"]
    AIE["AIE<br/>AI-assisted engineering<br/>(2 items)"]
    SIM["SIM<br/>Simulation and digital twins<br/>(2 items)"]
    OPS["OPS<br/>Deployment, operations and reliability<br/>(1 items)"]
  end
  subgraph classical["Classical core"]
    MATH["MATH<br/>Mathematics for robotics<br/>(0 items)"]
    KIN["KIN<br/>Kinematics and dynamics<br/>(1 items)"]
    CTRL["CTRL<br/>Control<br/>(0 items)"]
    PER["PER<br/>Perception<br/>(0 items)"]
    EST["EST<br/>State estimation<br/>(1 items)"]
    PLAN["PLAN<br/>Planning<br/>(1 items)"]
    LRN["LRN<br/>Learning for robotics<br/>(0 items)"]
    HW["HW<br/>Hardware and embedded systems<br/>(1 items)"]
    MAN["MAN<br/>Manipulation<br/>(0 items)"]
    HRI["HRI<br/>Human-robot interaction<br/>(0 items)"]
  end
  subgraph cross_cutting["Cross-cutting"]
    PRO["PRO<br/>Professional practice<br/>(9 items)"]
  end
  EST -->|1| PLAN
  KIN -->|1| EST
  KIN -->|1| SIM
  SIM -->|1| OPS
  SWE -->|2| AIE
  SWE -->|1| PRO
  SWE -->|1| SIM
  SYS -->|1| HW
  SYS -->|1| OPS
  SYS -->|1| PLAN
  SYS -->|4| PRO
  SYS -->|1| SWE
  classDef gap fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef core fill:#ffffff,stroke:#0096FF,color:#002D5F;
  class SYS,SWE,AIE,SIM,OPS gap;
  class MATH,KIN,CTRL,PER,EST,PLAN,LRN,HW,MAN,HRI,PRO core;
```
<!-- END GENERATED:ka-graph -->

## Status

<!-- BEGIN GENERATED:stats -->
- Version: **0.1.0-draft**
- Knowledge Areas: **16**, items: **25** (core 24, extended 1)
- Status: draft 25, review 0, stable 0, deprecated 0
- Concepts: **41**, frameworks: **3**, crosswalk rows: **129**
- Programme mappings: **2**, job profiles: **2**, labs registered: **2**
<!-- END GENERATED:stats -->

See also the generated [concept map](concepts.md).
