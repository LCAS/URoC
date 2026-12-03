# Mappings

Mappings connect the Body of Knowledge to the frameworks universities are accredited against, and to real programmes. They are what makes URoC useful for accreditation: a programme maps its modules to BoK items once, and the crosswalks turn that into evidence for each framework.

| Folder or file | Contents | Who edits |
|---|---|---|
| `frameworks/` | One YAML file per external framework with its outcome codes (AHEP4, CS2023, ST1317, ...) | Mappings team |
| `crosswalks/` | `bok-<framework>.csv`: which BoK items give evidence for which framework outcomes | Mappings team, reviewed by KA maintainers |
| `institutions.yaml` | Institutions that deliver mapped programmes: id, name, optional web page | Each programme's own team |
| `programmes/` | `<institution id>-<programme>.yaml`: how a degree's modules cover BoK items, with an optional link to the programme page | Each programme's own team |
| `coverage-rules.yaml` | Thresholds for stage 2, community recognition, and per-framework rules on how strongly Core items must cover every outcome | Steering group |

How it fits together:

```mermaid
flowchart LR
  P["Programme mapping<br/>module -> BoK items"] --> R["uroc programme"]
  C["Crosswalk<br/>BoK item -> framework outcome"] --> R
  F["Framework<br/>outcome list"] --> C
  K["Coverage rules"] --> R
  R --> M["Evidence matrix<br/>module x outcome"]
  R --> V["Core coverage report<br/>stage 2 check"]
```

Run `make programme-reports` to build reports for every programme. CI does this automatically on pull requests that change a programme file and posts the result as a comment. The guide is `docs/mapping-a-programme.md`.
