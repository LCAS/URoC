# Review and release

## Triage

- Issues from the forms are labelled `ka:<code>` automatically when they mention an item id.
- Each Knowledge Area maintainer watches their label and answers within two weeks.
- Each issue is closed with a decision: accepted (linked to the pull request), deferred (moved to a later milestone, with a reason) or declined (with a reason).

## Reviews

- `.github/CODEOWNERS` requests the Knowledge Area maintainer for every change in their folder.
- Content changes (outcomes, tiers, prerequisites) also need one reviewer from the other sector, academia or industry.
- Reviewers check against `docs/writing-items.md` and the crosswalk rationales.

## Release cycle

| When | Action | How |
|---|---|---|
| June | Release candidate | Update `VERSION` and `CITATION.cff`, move reviewed items to `review`, tag `vX.Y.0-rc.1`. The release workflow builds the PDF |
| June to July | Six-week public review | Announce it; collect comments as issues in the release milestone |
| September | Close every review issue with a decision | Maintainers |
| October (ROSCon UK) | Release | Move accepted items to `stable`, finalise `CHANGELOG.md`, update `VERSION`, tag `vX.Y.0` |

The release workflow checks that the tag matches `VERSION`, builds the PDF report and attaches it to a GitHub release. Connect the repository to Zenodo to get a DOI for each release.

## Versioning

Versions follow semantic versioning, with a `v` prefix on tags:
- **major:** items deprecated or outcomes changed in meaning;
- **minor:** new items or clarifications;
- **patch:** corrections.

Item ids never change.
