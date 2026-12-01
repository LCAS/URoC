# AIE: AI-assisted engineering

Competent and critical use of AI coding assistants: specification-first development, decomposition and context management, verification of generated code, security and provenance, knowing when not to delegate, and accountability for every commit.

## Scope

- **Group:** industry-gap
- **Tier:** Core
- Out of scope: how AI models work internally (LRN). AIE is about engineering practice with AI coding assistants.

Items for this Knowledge Area live in `bok/AIE/items/`, one YAML file per item, named after its id (for example `AIE-1.1.yaml`). See `docs/writing-items.md` before adding one.

## Maintainers

_Vacant._ The maintainer reviews every change in this folder (enforced through `.github/CODEOWNERS`), triages issues labelled `ka:AIE`, and recruits authors and a review panel. To volunteer, open an issue or contact the steering group (see `GOVERNANCE.md`).

## Open questions

- What does valid assessment look like when an assistant can complete most coursework?
- Which minimum practices (spec, tests, review log) should be required evidence?

## Items

<!-- BEGIN GENERATED:ka-items -->
| ID | Title | Tier | Status | Requires | Concepts | Frameworks |
|---|---|---|---|---|---|---|
| [AIE-1.1](items/AIE-1.1.yaml) | Specification-first development with AI assistants | core | draft | SWE-1.1 | specification, ai-coding-assistants | ahep4, cs2023 |
| [AIE-1.3](items/AIE-1.3.yaml) | Verifying AI-generated code | core | draft | AIE-1.1, SWE-3.2 | verification, ai-coding-assistants, accountability | ahep4, cs2023 |
<!-- END GENERATED:ka-items -->

## How the items build on each other

<!-- BEGIN GENERATED:ka-graph -->
```mermaid
flowchart TD
  AIE_1_1["AIE-1.1<br/>Specification-first development with AI assistants"]:::core
  AIE_1_3["AIE-1.3<br/>Verifying AI-generated code"]:::core
  SWE_1_1 --> AIE_1_1
  AIE_1_1 --> AIE_1_3
  SWE_3_2 --> AIE_1_3
  SWE_1_1(["SWE-1.1<br/>Version control and code review"]):::external
  SWE_3_2(["SWE-3.2<br/>Testing robot software"]):::external
  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;
  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;
  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;
  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;
```

Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.
<!-- END GENERATED:ka-graph -->
