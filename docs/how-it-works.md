# How it works

## Three kinds of content

| Content | Owned by | Changes | Lives in |
|---|---|---|---|
| **Body of Knowledge:** what a graduate can do | Working group, one maintainer per Knowledge Area | Slowly; released yearly | `bok/` |
| **Mappings:** how the BoK relates to frameworks and programmes | Mappings team (crosswalks); each programme team (its own mapping) | When frameworks or programmes change | `mappings/` |
| **Resources:** labs and teaching patterns | Their authors | Continuously | `labs/` (registry), `patterns/` |

Labs live in their own repositories, because they carry containers, simulation worlds and autograders, and have their own maintainers.

## The data model

```mermaid
flowchart LR
  KA["Knowledge Area<br/>bok/knowledge-areas.yaml"] --> I["Item<br/>bok/KA/items/ID.yaml"]
  CO["Concept<br/>bok/concepts.yaml"] --> I
  I -- requires --> I
  I --> X["Crosswalk row<br/>mappings/crosswalks/bok-FW.csv"]
  F["Framework outcome<br/>mappings/frameworks/FW.yaml"] --> X
  I --> P["Programme mapping<br/>mappings/programmes/*.yaml"]
  I --> L["Lab<br/>labs/registry.yaml"]
  I --> J["Job profile<br/>profiles/*.yaml"]
```

- **Item:** one competency, for example `SIM-2.3` Sim-to-real validation. It has an outcome ("The graduate can ..."), what evidences it, an example assessment, prerequisites (`requires`), and the concepts it is written around.
- **Concept:** a tool-independent idea such as `sim-to-real` or `interfaces`. Concepts link items across Knowledge Areas and keep outcomes stable when tools change. Tools appear only as an item's `reference_implementation`.
- **Crosswalk row:** "item `SYS-4.1` provides primary evidence for AHEP4 outcome `C9`", with a rationale.
- **Job profile:** "a field robotics engineer needs `SIM-2.3` at *apply*", informed by employers and recruiters. Profiles show how well programmes prepare for roles, and which items employers need most. See [Job profiles](job-profiles.md).
- **Programme mapping:** "module ROB2001 assesses `SWE-3.2`". Combined with the crosswalks, this produces the module by outcome matrix that accreditation panels ask for.

## Everything is checked and generated

Contributors edit small YAML and CSV files. The `uroc` tool then:
- **validates** that everything fits together: ids, references, cycles, codes, READMEs and documentation;
- **generates** the tables and Mermaid diagrams in every Knowledge Area README, the [concept map](bok/concepts.md), the framework coverage tables, and the synced instructions for AI agents;
- **reports** programme coverage and evidence matrices, and builds a PDF of the whole BoK.

CI runs all of this on every pull request. See [CI](ci.md).

## The process, borrowed from CyBOK

| CyBOK did | URoC does it with |
|---|---|
| Public scoping: surveys, workshops, position papers, a scope document | `scope/`, the position-paper issue form, Discussions |
| An editor and review panel per Knowledge Area | `CODEOWNERS` per `bok/<KA>/`, review panels in `bok/knowledge-areas.yaml` |
| Staged drafts and a time-limited public review, handled like bug tracking | Issue forms, `ka:` labels, a release candidate with a six-week review window |
| A mapping framework and worked examples for degree certification | `mappings/`, the programme template, generated reports |
| Small grants for resources | The lab registry and lab-proposal form |

## The recognition ladder

1. **Self-declared:** the programme's mapping is merged into `mappings/programmes/`.
2. **Community-recognised:** the mapping meets `mappings/coverage-rules.yaml`, confirmed by the mappings team.
3. **Professional body guidance:** IET, IMechE or BCS accept a URoC mapping as accreditation evidence.
4. **Certified:** an independent panel certifies programmes.
