# Sim-to-real with shared robots

**Problem.** Few institutions can give every student in a cohort of 100 a robot, but hardware experience exposes non-idealities that simulation hides.

**Suits.** SIM-1.1, SIM-2.3, EST-1.1, PLAN-1.1, OPS-1.1.

## Pattern

1. **Same interfaces everywhere.** Students develop against the same interfaces in simulation and on hardware, so the code runs unchanged on both (SYS-2.1).
2. **Simulation first.** All development and most testing happen in a shared simulation model of a low-cost teaching robot, inside the course dev-container (SWE-2.1).
3. **Booked hardware slots.** Teams book short slots on a small fleet of shared robots to validate their work. They arrive with a test plan, as SIM-2.3 asks.
4. **Logs come home.** Every hardware run is recorded, so analysis and debugging continue in simulation and on recorded data (SWE-3.2 regression tests).
5. **The gap is assessed.** Students explain the differences between simulated and real behaviour, rather than only demonstrating success.

## Costs and requirements

- A fleet of roughly one robot per 8 to 12 students, with charging and booking.
- Simulation models of the robot, shared across institutions.
- Networking that copes with many robots (see the 2025 workshop discussion of DDS and Zenoh).

## Open questions

Which low-cost robots should be the shared reference platforms, with community-maintained simulation models?
