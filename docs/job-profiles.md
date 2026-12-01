# Job profiles

Programme mappings say what a degree teaches. Job profiles say what a role needs. URoC links both through the same Body of Knowledge items, so it can show how well a programme prepares graduates for real jobs, and which items employers actually need.

## What a profile looks like

```yaml
id: profile-field-robotics-engineer
title: Field robotics engineer
level: graduate              # technician | graduate | experienced
summary: Deploys, configures and supports autonomous robots in working environments ...
sectors: [agri-food, logistics, inspection]
status: draft                # draft | validated
evidence:
  employers_consulted: 4
  recruiters_consulted: 2
  adverts_analysed: 120
  standards: [st1317]
endorsed_by: []              # only organisations that agreed to be named
needs:
  SIM-2.3: apply             # aware | apply | lead
  OPS-1.1: apply
  SYS-4.1: apply
  AIE-1.3: aware
current_tools: [ROS 2, Nav2, Docker, GNSS/RTK]
last_reviewed: "2026-12-01"
```

## Depth of need

| Depth | Means | A programme can show it by |
|---|---|---|
| **aware** | Understands it and recognises when it matters | Teaching it (`taught`) |
| **apply** | Does it independently to a professional standard | Assessing it (`assessed`) |
| **lead** | Sets direction, makes the judgement calls, guides others | Assessing it; leadership itself develops at work |

The three levels are a starting point. Aligning with SFIA (the Skills Framework for the Information Age, used by BCS) is an open question for the working group.

## What profiles are used for

1. **Programme fit.** `make programme-reports` adds a "Fit to job profiles" section to every programme report. `profiles/README.md` shows a programme-by-profile matrix. The fit score is the share of a profile's needs met at the required depth, with half credit for items met at a lower depth.
2. **Evidence for tiers.** The generated demand table counts how many profiles need each item. An Extended item needed by most profiles is a candidate for Core; a Core item no profile needs deserves a second look. Maintainers decide; the table gives the evidence.
3. **Careers.** Students and careers services can see which items lead to which roles.

## Where profiles come from

| Source | How it is used |
|---|---|
| **Employers** (through HARVEST, other Robotics Adoption Hubs and the AURA convening body, company partners) | Primary evidence: structured interviews or a short workshop per role |
| **Recruiters** | Patterns across many employers and what hiring managers ask for |
| **Standards** | ST1317 duties (Level 6 robotics engineer); the National Robotarium robotics technician apprenticeship study for the technician level |
| **Job adverts** | Trend signal only, from data that is partner-provided or licensed, not scraped. Adverts over-ask, so they never decide tiers alone |

## Rules

- **Validation.** A profile is `validated` only if at least two employers were consulted (`make validate` enforces this). Fictional examples can never be validated.
- **Endorsement.** Name an organisation in `endorsed_by` only with its recorded consent. Otherwise, describe the evidence in aggregate.
- **Items, not tools.** Needs are BoK items; tools go in `current_tools` and are reviewed with `last_reviewed`.
- **Gaps in the BoK.** If a role needs something the BoK lacks, open a "Propose a new item" issue rather than inventing an item id.
- **Review.** Review profiles yearly, alongside the BoK release.

## Commands

- `make profile-reports` writes a report per profile to `build/profiles/`: needs, tools, and fit for every programme.
- `make programme-reports` includes the fit to each profile.
- `make generate` refreshes the tables in `profiles/README.md`.
