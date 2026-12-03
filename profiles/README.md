# Job profiles

Job profiles describe roles that robotics graduates and technicians go into, in terms of Body of Knowledge items and the depth each role needs. They are informed by companies and recruiters, and they complement programme mappings: a mapping says what a degree teaches, a profile says what a job needs, and together they show how well a degree prepares for a role.

Each profile is one YAML file, `profile-<role>.yaml`, following `schema/profile.schema.json`. A profile has:

- `needs`: BoK item ids with a depth:
  - **aware**: understands it and knows when it matters;
  - **apply**: does it independently;
  - **lead**: sets direction and guides others.
- `current_tools`: the tools employers expect today. These are kept apart from the needs and dated by `last_reviewed`, so profiles survive tool changes.
- `evidence`: how many employers, recruiters and job adverts informed it, and which standards (for example `st1317`) it draws on.
- `endorsed_by`: organisations that agreed to be named. It stays empty without recorded consent.

A profile becomes `validated` only when at least two employers have been consulted; `make validate` enforces this. The two profiles here are **fictional examples** that show the format; they are not employer evidence.

Copy `_template.yaml` to start a new profile, then run `make generate` and `make check`. The full guide is `docs/job-profiles.md`.

## Profiles

<!-- BEGIN GENERATED:profile-table -->
| Profile | Level | Status | Items needed | Evidence | Fictional example |
|---|---|---|---|---|---|
| [Field robotics engineer](profile-field-robotics-engineer.yaml) | graduate | draft | 15 | 0 employers, 0 recruiters | yes |
| [Robotics software engineer](profile-robotics-software-engineer.yaml) | graduate | draft | 13 | 0 employers, 0 recruiters | yes |
<!-- END GENERATED:profile-table -->

## How programmes fit each profile

Share of each profile's needs that a programme meets at the required depth, with half credit for items met at a lower depth. Taught counts as *aware* and assessed as *apply*.

<!-- BEGIN GENERATED:programme-fit -->
| Programme | Field robotics engineer | Robotics software engineer |
|---|---|---|
| BEng (Hons) Robotics (worked example), Example University | 87% | 88% |
| MSc Robotics and Artificial Intelligence, University of Lincoln | 73% | 77% |
<!-- END GENERATED:programme-fit -->

## Demand for each item

<!-- BEGIN GENERATED:item-demand -->
Share of the 2 profiles that need each item. Hints flag tier questions for maintainers; they are not decisions, and they only mean something once profiles are employer-validated.

| Item | Title | Tier | Profiles needing it | At apply or lead | Hint |
|---|---|---|---|---|---|
| SYS-1.1 | Requirements and operational context | core | 1 (50%) | 0 |  |
| SYS-2.1 | System architecture and interfaces | core | 2 (100%) | 2 |  |
| SYS-4.1 | Hazard analysis and the hazard log | core | 1 (50%) | 1 |  |
| SWE-1.1 | Version control and code review | core | 2 (100%) | 2 |  |
| SWE-2.1 | Build, packaging and reproducible environments | core | 2 (100%) | 2 |  |
| SWE-3.2 | Testing robot software | core | 2 (100%) | 2 |  |
| SWE-4.1 | Contributing to an existing codebase | core | 2 (100%) | 2 |  |
| AIE-1.1 | Specification-first development with AI assistants | core | 1 (50%) | 1 |  |
| AIE-1.3 | Verifying AI-generated code | core | 2 (100%) | 1 |  |
| SIM-1.1 | Physics simulation and sensor models | core | 2 (100%) | 1 |  |
| SIM-2.3 | Sim-to-real validation | core | 2 (100%) | 1 |  |
| OPS-1.1 | Field trials and incident reporting | extended | 1 (50%) | 1 | consider Core |
| KIN-1.1 | Coordinate frames and transforms | core | 2 (100%) | 2 |  |
| EST-1.1 | Probabilistic localisation | core | 2 (100%) | 1 |  |
| PLAN-1.1 | Navigation in a known map | core | 2 (100%) | 1 |  |
| HW-1.1 | Selecting sensors, actuators, components and materials | core | 0 (0%) | 0 | no profile needs it |
| PRO-1.1 | Ethics and accountability in AI-assisted engineering | core | 2 (100%) | 2 |  |
| PRO-1.2 | Sustainability and lifecycle impact of robotic systems | core | 0 (0%) | 0 | no profile needs it |
| PRO-1.3 | Inclusive design of robotic systems | core | 0 (0%) | 0 | no profile needs it |
| PRO-2.1 | Communicating with technical and non-technical audiences | core | 0 (0%) | 0 | no profile needs it |
| PRO-2.2 | Critical evaluation of technical sources | core | 0 (0%) | 0 | no profile needs it |
| PRO-2.3 | Planning and recording professional development | core | 0 (0%) | 0 | no profile needs it |
| PRO-3.1 | Project management and commercial context | core | 0 (0%) | 0 | no profile needs it |
| PRO-3.2 | Regulation, standards and intellectual property | core | 0 (0%) | 0 | no profile needs it |
| PRO-3.3 | Quality management and continuous improvement | core | 0 (0%) | 0 | no profile needs it |
<!-- END GENERATED:item-demand -->
