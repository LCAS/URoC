---
applyTo: "bok/**/*.yaml"
---

# Writing Body of Knowledge items

- One item per file, at `bok/<KA>/items/<ID>.yaml`. The file name, `id` prefix and `ka` must agree.
- Start with the schema comment line used by existing items, so editors can validate the file.
- `outcome` starts with "The graduate can", describes something observable and names no tools.
- `evidenced_by` says what the student produces. `example_assessment` gives one concrete task.
- `concepts` must come from `bok/concepts.yaml`. `requires` lists only real prerequisites and must not create cycles.
- Tools and versions go in `reference_implementation` only.
- New items start as `status: draft` with `since` set to the next release (see `VERSION`).
- Never renumber or reuse ids; deprecate instead.
- After editing, run `make generate` then `make check`.
