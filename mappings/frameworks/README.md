# Frameworks

Reference lists of the outcomes in external frameworks, one YAML file per framework, following `schema/framework.schema.json`. The file name, the `id` field and the crosswalk suffix must match: `ahep4.yaml` pairs with `../crosswalks/bok-ahep4.csv`.

| File | Framework | State |
|---|---|---|
| `ahep4.yaml` | Engineering Council AHEP4, outcomes C1 to C18 | Paraphrased titles; `verified: false` |
| `cs2023.yaml` | ACM/IEEE-CS/AAAI CS2023 Knowledge Areas | Knowledge Area level; `verified: false` |
| `st1317.yaml` | Robotics engineer (degree) apprenticeship, Level 6 | KSBs entered with short titles and codes by API order; not yet verified |

## Rules

- Copy codes exactly from the official source, and never invent codes.
- Put official wording in `text` and short paraphrases in `title`.
- Set `verified: true` only after someone has checked every outcome word for word against the source. Record who checked it, and when, in the pull request.
- Planned additions: BCS accreditation criteria, QAA Computing (2022) and Engineering (2023) benchmarks, AHEP4 M outcomes (MEng).
