# Programme mappings

Each file maps one degree programme's modules to Body of Knowledge items. Publishing a mapping here is stage 1 of the recognition ladder (self-declared alignment).

1. Copy `_template.yaml` to `<institution>-<programme>.yaml`, using lower case and hyphens.
2. For every module, list the items it covers. Mark an item `assessed` when a summative assessment evidences it, and `taught` when it is covered without being assessed.
3. Open a pull request. CI validates the file and comments with a coverage report and an evidence matrix for each framework in `accreditation_frameworks`.

`example-university-beng-robotics.yaml` is a fictional worked example. It is deliberately incomplete so that its report shows what gaps look like.

The full guide is `docs/mapping-a-programme.md`.

## Current mappings

<!-- BEGIN GENERATED:programme-list -->
| File | Programme | Institution | BoK version | Modules | Fictional example |
|---|---|---|---|---|---|
| [example-university-beng-robotics.yaml](example-university-beng-robotics.yaml) | BEng (Hons) Robotics (worked example) | Example University | 0.1 | 5 | yes |
<!-- END GENERATED:programme-list -->
