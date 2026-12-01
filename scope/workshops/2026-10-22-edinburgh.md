# 2nd ROSCon UK Education Workshop, Edinburgh, 22 October 2026

"Bridging the gap between ROS education and industry requirements", ROSCon UK 2026. Workshop site: <https://ros2edu.github.io/>. The workshop's aims were:
1. to identify the top five gaps between academic outputs and hiring needs;
2. to establish a UK ROS Education working group;
3. to agree a roadmap to ROSCon UK 2027.

URoC was proposed there as a concrete deliverable for that roadmap. The working document is [Towards a UK Reference Curriculum for Robotic Systems](https://docs.google.com/document/d/1Ca5ph71__NL3ETrjxbtA-srHk16bNmZE_f84XPrhDjk/edit?usp=sharing).

## Points raised in the discussion and the proposed responses

| Point | Proposed response | Where in URoC |
|---|---|---|
| Safety and security of physical systems: cyber-security weaknesses and hardware faults become safety risks | Make safe and secure physical systems an explicit Core competency. Open: separate Knowledge Area, or a stronger SYS and PRO? | SYS-4.1, `security-by-design` concept, `scope/scope.md` |
| Are degree apprenticeships the answer? How does an undergraduate degree differ? | One BoK for both routes, with ST1317 as the shared employer reference; degrees need placements and industry-set projects | `mappings/frameworks/st1317.yaml`, `scope/scope.md` |
| Should we commit to ROS 2? Tool churn | Competencies are written on concepts; ROS 2 is the current reference implementation, reviewed yearly | `concepts` and `reference_implementation` fields |
| Sim-to-real transfer, also to address the cost of hardware | SIM requires transfer to hardware; develop in simulation, validate on shared robots | SIM-2.3, `patterns/sim-to-real-shared-robots.md` |
| Project-based learning is hard to scale | Collect and publish scalable patterns | `patterns/pbl-at-scale.md` |

## Not recorded here

The topic vote, breakout outcomes and named owners from the roadmap session. Add them if the organisers publish a write-up.
