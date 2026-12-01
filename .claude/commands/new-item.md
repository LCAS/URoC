---
description: Draft a new Body of Knowledge item
argument-hint: <Knowledge Area code> <short description of the competency>
---

Draft a new Body of Knowledge item for: $ARGUMENTS

1. Read `docs/writing-items.md`, `bok/knowledge-areas.yaml`, `bok/concepts.yaml` and the README of the target Knowledge Area, including its existing items.
2. Choose the next free id in the most suitable major group. Never reuse an id.
3. Create `bok/<KA>/items/<ID>.yaml` following `schema/item.schema.json`:
   - `status: draft`;
   - `since` set to the version in `VERSION` without the suffix;
   - an outcome starting "The graduate can" that names no tools;
   - existing concepts only.
4. Set `requires` to genuine prerequisites only, and check that they do not create a cycle.
5. Propose crosswalk rows for `mappings/crosswalks/bok-ahep4.csv` with a rationale each. Do not invent outcome codes.
6. Run `make generate` and `make check`, and fix any problems.
7. Summarise the item and anything a maintainer should judge (tier, prerequisites, mappings).
