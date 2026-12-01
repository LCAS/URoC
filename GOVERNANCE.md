# Governance

URoC follows the process that CyBOK used to go from a community-written body of knowledge to national degree certification, adapted for robotics. This document is a starting proposal for the working group established at the 2026 ROSCon UK Education Workshop; the working group will confirm or change it.

## Roles

| Role | Who | Responsibilities |
|---|---|---|
| Steering group | About six people: academics from engineering and computing programmes, industry representatives, a student or recent graduate | Scope, Knowledge Area list, schemas, coverage rules, releases, lab funding, relations with professional bodies |
| Knowledge Area maintainer | One or two per Knowledge Area (`bok/knowledge-areas.yaml`) | Triage issues labelled `ka:<code>`, review pull requests for their folder (enforced by CODEOWNERS), recruit authors and a review panel |
| Review panel | About five experts per Knowledge Area, from academia and industry | Review items during each release's public review window |
| Mappings team | Volunteers with accreditation experience | Frameworks, crosswalks, programme mapping support and stage 2 reviews |
| Contributors | Anyone | Issues, discussions, pull requests, position papers, labs |

## Decisions

- **Routine changes** are merged when the relevant maintainer approves and checks pass. Examples: wording, new draft items, crosswalk rows, programme mappings, labs.
- **Content changes** need, besides the maintainer, one reviewer from the other sector (academia or industry). Examples: new or changed outcomes, tiers, prerequisites.
- **Governance-sensitive changes** go to the steering group, decided by lazy consensus over seven days, or by majority vote if anyone objects. Examples: `schema/`, `bok/knowledge-areas.yaml`, `mappings/coverage-rules.yaml`, this file, licences.

## Release cycle

| When | What |
|---|---|
| November to May | Drafting on `main`; items move from `draft` to `review` |
| June | Release candidate tagged (e.g. `v1.0.0-rc.1`); six-week public review opens |
| July to September | Every review issue is closed with a decision: accepted, deferred or declined, with a reason |
| October (ROSCon UK) | Release tagged (e.g. `v1.0.0`) with changelog, PDF and DOI; public session on what changed |

Versions follow semantic versioning. A major version may deprecate items; a minor version adds or clarifies items; a patch version fixes errors. Item ids never change.

## Recognition ladder

1. **Self-declared:** a programme publishes its mapping in `mappings/programmes/`.
2. **Community-recognised:** the mappings team confirms that the mapping meets `mappings/coverage-rules.yaml`.
3. **Professional body guidance:** IET, IMechE or BCS accept a URoC mapping as accreditation evidence.
4. **Certified:** an independent panel certifies programmes against URoC.

Stages 3 and 4 need an anchor body. Which one (IET, UK-RAS, or a joint arrangement) is an open question.

## Custodian

The UK ROS Education working group, with endorsement sought from UK-RAS. The repository is hosted by the Lincoln Centre for Autonomous Systems (L-CAS) until the working group decides on a permanent home.
