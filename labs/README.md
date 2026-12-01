# Open labs

Open labs put the Body of Knowledge into practice: each one is a ready-to-teach exercise with a brief, a starter repository, a reproducible environment, automated checks and a marking rubric. Labs live in their own repositories so they can have their own maintainers, licences and release pace; this folder only holds the catalogue, `registry.yaml`.

## What a lab repository should contain

- `lab.yaml`: id, title, the BoK items covered, the AHEP4 outcomes evidenced, platform, licence, maintainers
- `brief.md`: the student-facing task, written around the BoK outcome
- `.devcontainer/`: a reproducible environment that runs on a student laptop and in CI
- `worlds/`: simulation worlds, so the lab works without hardware
- `tests/`: automated checks used for formative feedback or grading
- `rubric.md`: marking criteria tied to the item's "evidenced by" statement
- `instructor.md`: setup notes, timing, common problems, how to run it on shared robots

A `ros2edu/bok-lab-template` repository with this layout is planned.

## How to add a lab

1. Open a "Lab proposal" issue. It asks for the items covered, the platform, and whether you are applying for a bursary.
2. Once agreed, create the lab repository and add an entry to `registry.yaml` by pull request.
3. Move `status` from `proposed` to `in-development`, then `piloted` (used with students at least once), then `published` (meets the checklist above).

CI checks that every item in `covers` exists, and that piloted and published labs have a repository URL.

## Registered labs

<!-- BEGIN GENERATED:lab-table -->
| Lab | Status | Covers | Platform | Repository |
|---|---|---|---|---|
| ROS 2 teaching workspace with dev-containers (`lab-ros2-devcontainer-workspace`) | published | SWE-2.1, KIN-1.1 | ROS 2, VS Code dev-containers, Gazebo | [link](https://github.com/UoL-SoCS/cmp3103-ws) |
| Find a localisation failure in simulation, confirm it on a shared robot (`lab-sim-localisation-failure`) | proposed | SIM-2.3, EST-1.1, SWE-3.2 | ROS 2, Gazebo, Nav2, shared low-cost robots | - |
<!-- END GENERATED:lab-table -->

## Where labs are still needed

The aim is at least one lab for every item in the five industry-gap Knowledge Areas.

<!-- BEGIN GENERATED:lab-gaps -->
- **SYS**: 0 of 3 items have a lab; still needed for SYS-1.1, SYS-2.1, SYS-4.1
- **SWE**: 2 of 4 items have a lab; still needed for SWE-1.1, SWE-4.1
- **AIE**: 0 of 2 items have a lab; still needed for AIE-1.1, AIE-1.3
- **SIM**: 1 of 2 items have a lab; still needed for SIM-1.1
- **OPS**: 0 of 1 items have a lab; still needed for OPS-1.1
<!-- END GENERATED:lab-gaps -->
