# Schemas

JSON Schemas (draft 2020-12) that define every data file in the repository. `make validate` checks all files against them, and editors such as VS Code can use them for autocompletion (see `.vscode/settings.json`).

| Schema | Validates |
|---|---|
| `item.schema.json` | `bok/<KA>/items/*.yaml`, one Body of Knowledge item each |
| `knowledge-areas.schema.json` | `bok/knowledge-areas.yaml` |
| `concepts.schema.json` | `bok/concepts.yaml` |
| `framework.schema.json` | `mappings/frameworks/*.yaml` |
| `programme.schema.json` | `mappings/programmes/*.yaml` |
| `institutions.schema.json` | `mappings/institutions.yaml` |
| `labs.schema.json` | `labs/registry.yaml` |
| `coverage-rules.schema.json` | `mappings/coverage-rules.yaml` |
| `profile.schema.json` | `profiles/*.yaml`, one job profile each |

Schemas check the shape of each file. Rules that need more than one file (for example "every `requires` id exists" or "no prerequisite cycles") are in `tools/uroc/validate.py`.

Changing a schema changes what contributors may write, so schema changes need steering group approval (see `GOVERNANCE.md`). The field table in `AGENTS.md` is generated from `item.schema.json`, so descriptions here are what agents read.
