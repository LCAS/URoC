# Mapping a programme

Mapping your degree to URoC gives you:
- an external reference point for validation and periodic review;
- a draft evidence matrix for accreditation;
- stage 1 recognition: self-declared alignment.

## Steps

1. Add your institution to `mappings/institutions.yaml` if it is not there yet: a kebab-case `id` (for example `university-of-lincoln`), its `name` and, optionally, its `url`.
2. Copy `mappings/programmes/_template.yaml` to `mappings/programmes/<institution id>-<programme>.yaml`. Set `institution` to the institution id and, optionally, `url` to the programme's public web page.
3. List your modules with code, title, credits and FHEQ (Framework for Higher Education Qualifications) level. Set `compulsory: false` on optional modules; modules are compulsory by default.
4. For each module, add the BoK items it covers under `covers`:
   - `assessed`: a summative assessment provides evidence for the item's outcome;
   - `taught`: the item is covered in teaching but not assessed.
5. Set `accreditation_frameworks` to the frameworks the programme is accredited against or seeks accreditation for (for example `[ahep4]`). The report has an evidence matrix for every framework in `mappings/frameworks/`; the declared ones come first.
6. Run `make validate` and `make programme-reports`, or just open a pull request. CI comments with the report.

## Reading the report

The report for the fictional example (`mappings/programmes/example-university-beng-robotics.yaml`) shows each section:

- **Core coverage.** This is the share of Core items that are assessed, compared with `mappings/coverage-rules.yaml`. Stage 2 (community recognition) also requires at least one assessed Core item in each listed Knowledge Area.
- **Taught but not assessed.** These are candidates for an extra assessment component.
- **Not covered.** These are Core items your programme does not address.
- **Evidence matrix.** This is modules against framework outcomes, derived through the crosswalks:
  - **A**: assessed, primary mapping;
  - **a**: assessed, supporting;
  - **T**: taught, primary;
  - **t**: taught, supporting.

  Optional modules are marked *(optional)*. Below the matrix, each outcome is classified by the best evidence every graduate is guaranteed, whatever options they take:
  - assessed with primary evidence in a compulsory module (met);
  - assessed in compulsory modules, but only through supporting mappings;
  - assessed only in optional modules;
  - taught but not assessed;
  - no evidence from BoK items.

  Accreditation frameworks such as AHEP4 require every outcome to be met by every variant of the programme, so the second to fifth lists are the ones to act on. Outcomes with no BoK evidence may still be met by content outside the BoK, such as general engineering science.

## Keeping it current

Record the `bok_version` you mapped against. When a new version is released, the changelog lists new and deprecated item ids, and validation warns about mappings that use deprecated items.

## Confidentiality

Only the programme's own team should publish its mapping. If you would like feedback before publishing, ask a maintainer for a private review.
