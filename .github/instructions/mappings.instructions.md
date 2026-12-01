---
applyTo: "mappings/**"
---

# Editing mappings

- Framework files list official outcome codes only. Never invent or guess codes. Keep `verified: false` until someone has checked the file word for word against the official source.
- Crosswalk rows (`mappings/crosswalks/bok-<framework>.csv`) need a `strength` of `primary` or `supporting` and a one-line `rationale` a reviewer can judge.
- Programme mappings mark each item `taught` or `assessed`. Only a real programme's own team may add or change its mapping. Examples must be fictional and set `fictional: true`.
- Changing `mappings/coverage-rules.yaml` needs steering group approval.
- Run `make check` and `make programme-reports` after editing.
