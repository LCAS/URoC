---
applyTo: "profiles/**"
---

# Editing job profiles

- One profile per file, `profiles/profile-<role>.yaml`, with the file name equal to the `id`.
- `needs` lists BoK item ids only, each with `aware`, `apply` or `lead`. If a role needs something the BoK lacks, propose a new item instead of inventing an id.
- Tools go in `current_tools`, dated by `last_reviewed`.
- Never invent employer evidence or endorsements. Name organisations in `endorsed_by` only with recorded consent.
- Examples are `fictional: true` and stay `status: draft`. A profile can be `validated` only with at least two employers consulted.
- Run `make generate` and `make check`, then `make profile-reports`.
