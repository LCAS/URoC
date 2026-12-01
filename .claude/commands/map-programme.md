---
description: Create or update a programme mapping and explain its report
argument-hint: <path to programme mapping, or description of the programme>
---

Help map a programme: $ARGUMENTS

1. Read `docs/mapping-a-programme.md` and `mappings/programmes/_template.yaml`.
2. Only work with information the programme team provides. Never invent modules for a real programme. For a demonstration, create a fictional programme with `fictional: true`.
3. Create or update `mappings/programmes/<institution>-<programme>.yaml`. Mark each item `assessed` only if a summative assessment evidences it.
4. Run `make validate` and `make programme-reports`. Explain the report in plain language:
   - Core coverage against `mappings/coverage-rules.yaml`;
   - framework outcomes with no evidence;
   - items taught but not assessed.
