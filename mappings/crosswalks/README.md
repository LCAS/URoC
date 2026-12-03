# Crosswalks

A crosswalk records which Body of Knowledge items provide evidence for which outcomes of an external framework. There is one CSV file per framework, named `bok-<framework id>.csv`, with these columns:

| Column | Meaning |
|---|---|
| `bok_id` | Item id, e.g. `SWE-3.2` |
| `outcome` | Outcome code from `../frameworks/<id>.yaml`, e.g. `C12` |
| `strength` | `primary` (the item is a main source of evidence) or `supporting` |
| `rationale` | One line explaining why; reviewers read this |

Use `primary` only when the item's `evidenced_by` would, on its own, show the outcome at the level the framework sets (for example "complex problems" for AHEP4 C outcomes). If it shows only part of the outcome, or a lower level, use `supporting` and say what is missing in the rationale.

Crosswalks are the single source of truth for mappings: items do not list their framework outcomes themselves. The generated item pages and reports look them up here.

Example rows from `bok-ahep4.csv`:

```csv
bok_id,outcome,strength,rationale
SYS-4.1,C9,primary,Hazard log is a risk management process
SWE-3.2,C12,primary,Testing is systematic practical investigation of software behaviour
```

`make validate` checks that every item and outcome code exists and that no pair appears twice. For each framework listed under `framework_coverage` in `../coverage-rules.yaml`, it also warns about outcomes that no Core item covers at the required strength. The current crosswalks are an illustrative first draft for discussion.

## Coverage of each framework

<!-- BEGIN GENERATED:framework-coverage -->
### Engineering Council AHEP fourth edition, learning outcomes for BEng (Hons) degrees accredited for CEng (`ahep4`)

| Outcome | Title | Primary | Supporting |
|---|---|---|---|
| C1 | Apply mathematics, science and engineering principles to complex problems | [EST-1.1](../../bok/EST/items/EST-1.1.yaml), [KIN-1.1](../../bok/KIN/items/KIN-1.1.yaml) | - |
| C2 | Formulate and analyse complex problems to reach substantiated conclusions | [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) | [EST-1.1](../../bok/EST/items/EST-1.1.yaml), [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml), [SIM-2.3](../../bok/SIM/items/SIM-2.3.yaml) |
| C3 | Select and apply computational and analytical techniques; recognise their limitations | [AIE-1.3](../../bok/AIE/items/AIE-1.3.yaml), [SIM-1.1](../../bok/SIM/items/SIM-1.1.yaml) | [AIE-1.1](../../bok/AIE/items/AIE-1.1.yaml) |
| C4 | Select and evaluate technical literature and other sources | [PRO-2.2](../../bok/PRO/items/PRO-2.2.yaml) | [AIE-1.3](../../bok/AIE/items/AIE-1.3.yaml) |
| C5 | Design solutions for complex problems that meet a combination of needs | [SYS-1.1](../../bok/SYS/items/SYS-1.1.yaml) | [HW-1.1](../../bok/HW/items/HW-1.1.yaml), [PRO-1.2](../../bok/PRO/items/PRO-1.2.yaml), [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) |
| C6 | Apply an integrated or systems approach to complex problems | [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml), [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) | [SYS-1.1](../../bok/SYS/items/SYS-1.1.yaml) |
| C7 | Evaluate environmental and societal impact; minimise adverse impacts | [PRO-1.2](../../bok/PRO/items/PRO-1.2.yaml) | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) |
| C8 | Identify and analyse ethical concerns; make reasoned ethical choices | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) | [AIE-1.3](../../bok/AIE/items/AIE-1.3.yaml), [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml) |
| C9 | Use a risk management process to identify, evaluate and mitigate risks | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) | [PRO-3.2](../../bok/PRO/items/PRO-3.2.yaml) |
| C10 | Adopt a holistic and proportionate approach to mitigating security risks | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) | - |
| C11 | Adopt an inclusive approach to engineering practice | [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml) | - |
| C12 | Use practical laboratory and workshop skills to investigate complex problems | [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml), [SIM-2.3](../../bok/SIM/items/SIM-2.3.yaml) | [HW-1.1](../../bok/HW/items/HW-1.1.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml) |
| C13 | Select and apply materials, equipment, technologies and processes; recognise limitations | [HW-1.1](../../bok/HW/items/HW-1.1.yaml) | [SWE-2.1](../../bok/SWE/items/SWE-2.1.yaml) |
| C14 | Discuss quality management systems and continuous improvement | [PRO-3.3](../../bok/PRO/items/PRO-3.3.yaml) | [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml), [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml) |
| C15 | Apply engineering management principles, commercial context and legal matters | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml), [PRO-3.2](../../bok/PRO/items/PRO-3.2.yaml) | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) |
| C16 | Function effectively as an individual and as a member or leader of a team | [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml) | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml), [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) |
| C17 | Communicate effectively with technical and non-technical audiences | [PRO-2.1](../../bok/PRO/items/PRO-2.1.yaml) | [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml) |
| C18 | Plan and record self-learning and development | [PRO-2.3](../../bok/PRO/items/PRO-2.3.yaml) | - |

Outcomes with no mapped BoK item: none.

### ACM/IEEE-CS/AAAI Computer Science Curricula 2023, Knowledge Areas (`cs2023`)

| Outcome | Title | Primary | Supporting |
|---|---|---|---|
| AI | Artificial Intelligence | [EST-1.1](../../bok/EST/items/EST-1.1.yaml), [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml) | - |
| AL | Algorithmic Foundations | - | - |
| AR | Architecture and Organization | - | - |
| DM | Data Management | - | - |
| FPL | Foundations of Programming Languages | - | - |
| GIT | Graphics and Interactive Techniques | - | - |
| HCI | Human-Computer Interaction | - | - |
| MSF | Mathematical and Statistical Foundations | [KIN-1.1](../../bok/KIN/items/KIN-1.1.yaml) | - |
| NC | Networking and Communication | - | - |
| OS | Operating Systems | - | - |
| PDC | Parallel and Distributed Computing | - | [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) |
| SDF | Software Development Fundamentals | - | - |
| SE | Software Engineering | [AIE-1.1](../../bok/AIE/items/AIE-1.1.yaml), [AIE-1.3](../../bok/AIE/items/AIE-1.3.yaml), [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml), [SWE-2.1](../../bok/SWE/items/SWE-2.1.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml), [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml), [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) | - |
| SEC | Security | - | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) |
| SEP | Society, Ethics and Professionalism | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) | [AIE-1.3](../../bok/AIE/items/AIE-1.3.yaml) |
| SF | Systems Fundamentals | - | - |
| SPD | Specialized Platform Development | [SIM-1.1](../../bok/SIM/items/SIM-1.1.yaml) | - |

Outcomes with no mapped BoK item: AL, AR, DM, FPL, GIT, HCI, NC, OS, SDF, SF.

### Robotics engineer (degree) apprenticeship standard, Level 6 (`st1317`)

| Outcome | Title | Primary | Supporting |
|---|---|---|---|
| K1 | Principles of mechanical design: material selection, manufacturing processes, robot types and configurations | [HW-1.1](../../bok/HW/items/HW-1.1.yaml) | - |
| K2 | Engineering mathematics to model robotic systems using advanced mathematical techniques | [KIN-1.1](../../bok/KIN/items/KIN-1.1.yaml) | [EST-1.1](../../bok/EST/items/EST-1.1.yaml) |
| K3 | Principles of electronic engineering: networks and electronic circuit design | - | - |
| K4 | Principles of robotics control: kinematics, dynamics, robot programming structure and control algorithms | - | [KIN-1.1](../../bok/KIN/items/KIN-1.1.yaml), [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml) |
| K5 | Robot and computer program design, structure, concepts, compilers and logic, and programming languages for robotics | - | [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) |
| K6 | Principles of software engineering: object-oriented programming, software architecture and version control | - | [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml), [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) |
| K7 | Principles of safety: safety standards, hazard identification, risk assessment and risk mitigation | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) | [PRO-3.2](../../bok/PRO/items/PRO-3.2.yaml) |
| K8 | Communication techniques, protocols and interface methods for integrating robotic systems | [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) | - |
| K9 | Computer and machine vision for robotics: 3D computer vision and point clouds | - | - |
| K10 | Human factors for robotics: ergonomics, safety design, trust, acceptance and situational awareness | - | [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml) |
| K11 | Principles of human-robot interaction: user-centred design, human-robot and human-computer interfaces | - | [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml) |
| K12 | Artificial intelligence and machine learning algorithms and techniques for robotics | - | - |
| K13 | Autonomous systems design: perception, decision making, locomotion and robot ethics | - | [EST-1.1](../../bok/EST/items/EST-1.1.yaml), [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml), [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) |
| K14 | Systems thinking for sustainability in robotics: energy management, waste reduction and circular economy | [PRO-1.2](../../bok/PRO/items/PRO-1.2.yaml) | - |
| K15 | Industrial research and strategy: factory planning, scheduling, processes, lean production and supply chain | - | [PRO-3.3](../../bok/PRO/items/PRO-3.3.yaml) |
| K16 | Project management: planning, scheduling, budgeting, risk management and resource management | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml) | - |
| K17 | Communication techniques: oral, written and presentations | [PRO-2.1](../../bok/PRO/items/PRO-2.1.yaml) | - |
| K18 | Robot sensors and how to select and install them in robotic systems | [HW-1.1](../../bok/HW/items/HW-1.1.yaml) | [SIM-1.1](../../bok/SIM/items/SIM-1.1.yaml) |
| K19 | Data analysis: selecting and using measurement devices and interpreting data | - | [HW-1.1](../../bok/HW/items/HW-1.1.yaml), [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml) |
| K20 | Critical thinking and problem-solving techniques | [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) | [PRO-2.2](../../bok/PRO/items/PRO-2.2.yaml) |
| S1 | Communicate and guide others through design models, reports, drawings, specifications and presentations | [PRO-2.1](../../bok/PRO/items/PRO-2.1.yaml) | [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml) |
| S2 | Manage competing interests inside and outside the organisation, for example by negotiation | - | [SYS-1.1](../../bok/SYS/items/SYS-1.1.yaml) |
| S3 | Seek input from others to manage relationships | - | [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml) |
| S4 | Apply analytical and critical thinking to developing technology solutions | - | [PRO-2.2](../../bok/PRO/items/PRO-2.2.yaml), [SIM-2.3](../../bok/SIM/items/SIM-2.3.yaml) |
| S5 | Apply structured problem-solving techniques to systems and situations | [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) | [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml) |
| S6 | Plan, lead and conduct industrial research using literature and other media | [PRO-2.2](../../bok/PRO/items/PRO-2.2.yaml) | - |
| S7 | Design robotic processes considering human factors, sustainability, efficiency and safety, through modelling | - | [PRO-1.2](../../bok/PRO/items/PRO-1.2.yaml), [SYS-2.1](../../bok/SYS/items/SYS-2.1.yaml), [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) |
| S8 | Produce robot designs at component and system level using CAD and robot simulation | - | [SIM-1.1](../../bok/SIM/items/SIM-1.1.yaml) |
| S9 | Generate and present business cases to support design decisions and show return on investment | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml) | - |
| S10 | Manage planning, budgeting and organisation of tasks, people and resources using management systems | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml) | - |
| S11 | Select appropriate components and vendors for robot system development | [HW-1.1](../../bok/HW/items/HW-1.1.yaml) | - |
| S12 | Manage project risks through identification, assessment, mitigation and monitoring | [PRO-3.1](../../bok/PRO/items/PRO-3.1.yaml) | - |
| S13 | Assess robot system safety compliance through hazard identification, risk assessment and mitigation | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) | [PRO-3.2](../../bok/PRO/items/PRO-3.2.yaml) |
| S14 | Generate robot programs to perform tasks | - | [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml), [SWE-4.1](../../bok/SWE/items/SWE-4.1.yaml) |
| S15 | Apply systems engineering techniques and software development methodologies in robot system development | - | [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml), [SYS-1.1](../../bok/SYS/items/SYS-1.1.yaml) |
| S16 | Develop and test robotic systems by integrating off-the-shelf or bespoke components | [PLAN-1.1](../../bok/PLAN/items/PLAN-1.1.yaml) | [SIM-2.3](../../bok/SIM/items/SIM-2.3.yaml), [SWE-3.2](../../bok/SWE/items/SWE-3.2.yaml) |
| S17 | Evaluate robotic systems for human-robot interaction with regard to human factors, safety and ethics | - | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml), [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml), [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) |
| S18 | Install and integrate sensors and instrumentation in robotic systems | - | [HW-1.1](../../bok/HW/items/HW-1.1.yaml), [KIN-1.1](../../bok/KIN/items/KIN-1.1.yaml) |
| S19 | Perform measurements and analyse data using measurement devices and analytical software | [HW-1.1](../../bok/HW/items/HW-1.1.yaml), [OPS-1.1](../../bok/OPS/items/OPS-1.1.yaml) | [SIM-2.3](../../bok/SIM/items/SIM-2.3.yaml) |
| B1 | Act as a role model and advocate for health and safety across the team | - | [SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml) |
| B2 | Act in a professional and ethical manner | - | [PRO-1.1](../../bok/PRO/items/PRO-1.1.yaml) |
| B3 | Collaborate and promote teamwork across disciplines | - | [SWE-1.1](../../bok/SWE/items/SWE-1.1.yaml) |
| B4 | Commit to their own and support others' professional development | - | [PRO-2.3](../../bok/PRO/items/PRO-2.3.yaml) |
| B5 | Lead by example to promote innovation | - | - |
| B6 | Lead by example to promote accessibility, equality, diversity and inclusion | - | [PRO-1.3](../../bok/PRO/items/PRO-1.3.yaml) |
| B7 | Adapt and show resilience to challenging or changing situations | - | - |
| B8 | Act as a role model and advocate for environmental and sustainable practices | - | [PRO-1.2](../../bok/PRO/items/PRO-1.2.yaml) |

Outcomes with no mapped BoK item: K3, K9, K12, B5, B7.
<!-- END GENERATED:framework-coverage -->
