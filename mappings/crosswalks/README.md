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

_Outcome list not yet populated (Placeholder. The knowledge, skills and behaviours (KSBs) are to be copied from the published standard by a maintainer, with their official codes, before a crosswalk is added. Do not invent codes.
)._
<!-- END GENERATED:framework-coverage -->
