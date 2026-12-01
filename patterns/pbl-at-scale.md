# Project-based learning at scale

**Problem.** Project-based learning (PBL) suits the industry-gap Knowledge Areas, but supervision load, hardware access and fair assessment make it hard to run for cohorts of 100 or more.

**Suits.** SYS, SWE, AIE, OPS and PRO items, especially SYS-1.1, SWE-1.1, SWE-4.1 and PRO-1.1.

## Pattern: a project spine

- **Spine.** In each semester of years 1 and 2, students take three conventional theory modules and one project-based module, giving six project modules through the degree. The final year adds an individual project.
- **Two strands.** Every project module develops a technical strand and a professional strand together:

| Year | Technical focus | Professional focus | Project themes |
|---|---|---|---|
| 1 | Engineering design, programming, mathematics | Learning styles, teamwork, roles and responsibilities | Design; collaboration |
| 2 | Software development, mechatronics, digital electronics | Evaluating, analysing and communicating results | Evaluation; communication |
| 3 | System deployment and automation | Industry and community projects; entrepreneurship | Entrepreneurship; community |

- **Assessment.** Assessment combines individual and group components, so individual learning stays visible. The final project is assessed by dissertation, viva and poster.
- **Industry.** An advisory board proposes challenges each year and attends the showcase.
- **Inclusion.** Applied projects with visible social benefit (healthcare, environment) help attract under-represented students.

The design was adapted from the project-based approach of Olin College of Engineering, with staff trained in it before launch. It was planned for a small cohort.

## Making it scale (to be tested)

- **Shared project frameworks.** Use a common starter repository and dev-container for all teams (see SWE-2.1), so staff support one environment.
- **Staged milestones with automated checks.** CI on each team repository gives formative feedback without staff time (SWE-3.2).
- **Defined team roles.** Rotate roles such as integrator, tester and safety lead, so individual contributions can be assessed.
- **Peer review between teams.** Teams review each other's pull requests, which builds code review skill (SWE-1.1) and spreads the marking load.
- **Assess what the robot achieves.** Use common scenarios, run in simulation and then on shared robots (see `sim-to-real-shared-robots.md`).

## Open questions

Does the spine work for 100 or more students per year, and what staff-to-student ratio does it need? Contributions with evidence are welcome.
