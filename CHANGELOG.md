# Changelog

All notable changes to the Body of Knowledge, by release. Item ids are listed so that programmes can see what affects their mappings. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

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
