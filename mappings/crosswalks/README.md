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
| C1 | Apply mathematics, science and engineering principles to complex problems | 2 | - |
| C2 | Formulate and analyse complex problems to reach substantiated conclusions | 1 | 3 |
| C3 | Select and apply computational and analytical techniques; recognise their limitations | 2 | 1 |
| C4 | Select and evaluate technical literature and other sources | - | 1 |
| C5 | Design solutions for complex problems that meet a combination of needs | 1 | 1 |
| C6 | Apply an integrated or systems approach to complex problems | 2 | 1 |
| C7 | Evaluate environmental and societal impact; minimise adverse impacts | - | 1 |
| C8 | Identify and analyse ethical concerns; make reasoned ethical choices | 1 | 1 |
| C9 | Use a risk management process to identify, evaluate and mitigate risks | 1 | - |
| C10 | Adopt a holistic and proportionate approach to mitigating security risks | 1 | - |
| C11 | Adopt an inclusive approach to engineering practice | - | - |
| C12 | Use practical laboratory and workshop skills to investigate complex problems | 2 | 1 |
| C13 | Select and apply materials, equipment, technologies and processes; recognise limitations | - | 1 |
| C14 | Discuss quality management systems and continuous improvement | - | 3 |
| C15 | Apply engineering management principles, commercial context and legal matters | - | 1 |
| C16 | Function effectively as an individual and as a member or leader of a team | 1 | 1 |
| C17 | Communicate effectively with technical and non-technical audiences | - | 1 |
| C18 | Plan and record self-learning and development | - | - |

Outcomes with no mapped BoK item: C11, C18.

### ACM/IEEE-CS/AAAI Computer Science Curricula 2023, Knowledge Areas (`cs2023`)

| Outcome | Title | Primary | Supporting |
|---|---|---|---|
| AI | Artificial Intelligence | 2 | - |
| AL | Algorithmic Foundations | - | - |
| AR | Architecture and Organization | - | - |
| DM | Data Management | - | - |
| FPL | Foundations of Programming Languages | - | - |
| GIT | Graphics and Interactive Techniques | - | - |
| HCI | Human-Computer Interaction | - | - |
| MSF | Mathematical and Statistical Foundations | 1 | - |
| NC | Networking and Communication | - | - |
| OS | Operating Systems | - | - |
| PDC | Parallel and Distributed Computing | - | 1 |
| SDF | Software Development Fundamentals | - | - |
| SE | Software Engineering | 7 | - |
| SEC | Security | - | 1 |
| SEP | Society, Ethics and Professionalism | 1 | 1 |
| SF | Systems Fundamentals | - | - |
| SPD | Specialized Platform Development | 1 | - |

Outcomes with no mapped BoK item: AL, AR, DM, FPL, GIT, HCI, NC, OS, SDF, SF.

### Robotics engineer (degree) apprenticeship standard, Level 6 (`st1317`)

_Outcome list not yet populated (Placeholder. The knowledge, skills and behaviours (KSBs) are to be copied from the published standard by a maintainer, with their official codes, before a crosswalk is added. Do not invent codes.
)._
<!-- END GENERATED:framework-coverage -->
