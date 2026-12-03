# Changelog

All notable changes to the Body of Knowledge, by release. Item ids are listed so that programmes can see what affects their mappings. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

### Changed (AHEP4 alignment)
- `mappings/crosswalks/bok-ahep4.csv` audited against the AHEP4 C outcomes. SWE-2.1 to C13, SWE-3.2 to C12 and AIE-1.1 to C3 are now `supporting`. New supporting rows: SWE-1.1 to C14, AIE-1.3 to C4, OPS-1.1 to C2 and C14, PRO-1.1 to C15.
- The crosswalk README defines when a mapping is `primary`, for every framework.
- PRO and HW summaries in `bok/knowledge-areas.yaml` widened to cover the new items below.

### Added (items for AHEP4 gaps)
- PRO-1.2 Sustainability and lifecycle impact of robotic systems (C7).
- PRO-1.3 Inclusive design of robotic systems (C11).
- PRO-2.1 Communicating with technical and non-technical audiences (C17).
- PRO-2.2 Critical evaluation of technical sources (C4).
- PRO-2.3 Planning and recording professional development (C18).
- PRO-3.1 Project management and commercial context (C15).
- PRO-3.2 Regulation, standards and intellectual property (C15).
- PRO-3.3 Quality management and continuous improvement (C14).
- HW-1.1 Selecting sensors, actuators, components and materials (C13).
- Nine concepts in `bok/concepts.yaml`: sustainability, inclusive-design, technical-communication, critical-appraisal, professional-development, project-management, regulation-and-standards, quality-management, component-selection.
- Every AHEP4 C outcome now has a primary mapping from at least one Core item.

### Changed (programme reports)
- Programme reports include an evidence matrix and coverage for every framework, declared ones first; the others are marked for reference.
- The programme list in `mappings/programmes/README.md` shows, per framework, the outcomes assessed with primary evidence in compulsory modules.

### Added (ST1317 crosswalk)
- `mappings/frameworks/st1317.yaml`: the 47 knowledge, skills and behaviours (KSBs) of the Robotics engineer (degree) apprenticeship standard, version 1.2, with short titles. Codes follow the order of the Skills England API and are not yet verified.
- `mappings/crosswalks/bok-st1317.csv`: first draft crosswalk from BoK items to the KSBs.

### Added (framework coverage rules)
- `framework_coverage` in `mappings/coverage-rules.yaml` (and its schema): for each listed framework, the minimum crosswalk strength every outcome needs from at least one Core item. `uroc validate` warns about outcomes that fall short. AHEP4 requires `primary`.
- Optional `compulsory` flag on programme modules (default true). Programme reports mark optional modules and classify each framework outcome by the evidence every graduate is guaranteed, including outcomes assessed only in optional modules.

### Added (institutions)
- `mappings/institutions.yaml` and `schema/institutions.schema.json`: a registry of institutions that deliver mapped programmes.
- Programme mappings refer to their institution by id and may give a `url` for the programme page. Validation checks the id exists, that fictional programmes belong to fictional institutions, and that the file name starts with the institution id.
- Reports, the programme list and job-profile fit tables show programmes as "programme, institution", with links where given.
- First real programme mapping: MSc Robotics and Artificial Intelligence, University of Lincoln (draft).

### Added (VS Code extension, issue #7)
- `tooling/vscode-uroc/`: VS Code extension with:
  - schema validation;
  - completion, hover and go to definition against the data model;
  - `uroc validate` findings in the Problems panel;
  - local build commands and tasks;
  - Body of Knowledge, job profile and programme browsers;
  - a New item command.
- `.vscode/` tasks and launch configuration to build, install and run the extension.
- `uroc validate --format json`.
- `make extension`, `make extension-install`, `make extension-test`; CI workflow `vscode-extension.yml`.

### Added (job profiles, issue #5)
- `profiles/` with a schema and two fictional example profiles (field robotics engineer, robotics software engineer).
- Validation, generated profile index, programme-by-profile fit matrix and item demand table.
- `uroc profile` command and `make profile-reports`.
- Fit to job profiles in programme reports and in the PDF report.
- `docs/job-profiles.md`.

### Added
- Repository structure, schemas, `uroc` tooling, CI and agent instructions.
- Sixteen Knowledge Areas.
- Example items:
  - SYS-1.1, SYS-2.1, SYS-4.1;
  - SWE-1.1, SWE-2.1, SWE-3.2, SWE-4.1;
  - AIE-1.1, AIE-1.3;
  - SIM-1.1, SIM-2.3;
  - OPS-1.1;
  - KIN-1.1, EST-1.1, PLAN-1.1;
  - PRO-1.1.
- Frameworks: AHEP4 (paraphrased, unverified), CS2023 (Knowledge Area level), ST1317 (placeholder).
- Illustrative crosswalks to AHEP4 and CS2023, and a fictional programme mapping.
