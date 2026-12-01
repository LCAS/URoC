# Writing items

An item is one competency a graduate should have. Good items are specific, observable, assessable and independent of tools.

## Anatomy of an item

```yaml
id: SWE-3.2                       # permanent: never renumber or reuse
title: Testing robot software     # short, sentence case
ka: SWE                           # matches the folder and the id prefix
tier: core                        # core | extended
status: draft                     # draft | review | stable | deprecated
since: "0.1"                      # first BoK version containing it
outcome: >
  The graduate can design and run unit, integration and system tests for a multi-component
  robot software system, including regression tests on recorded sensor data, and automate
  them in continuous integration.
evidenced_by: A CI pipeline that runs the tests on every change, with a short report on coverage.
concepts: [testing, regression-testing, continuous-integration]
requires: [SWE-2.1]
reference_implementation: [launch_testing, rosbag2, colcon test, GitHub Actions]
example_assessment: Add tests and CI to an existing ROS 2 package and show a regression being caught.
```

The full field list is in `schema/item.schema.json` and in `AGENTS.md`.

## Rules of thumb

- **Outcome:** start with "The graduate can", use one observable verb phrase (design, configure, explain and justify), and aim for one to three sentences.
- **No tools in outcomes.** "Automate them in continuous integration", not "write GitHub Actions workflows". Tools go in `reference_implementation`, which maintainers review every release.
- **Evidence:** `evidenced_by` names an artefact a marker could look at. If you cannot name one, the outcome is too vague.
- **Tier:**
  - Core means every graduate of a robotic systems programme, whatever the specialism.
  - When in doubt, choose Extended.
  - Core items in an Extended Knowledge Area trigger a warning.
- **Prerequisites:** list only items a student genuinely needs first. The generated diagrams make the chains visible, so check that they look sensible.
- **Concepts:** pick one to four concepts from `bok/concepts.yaml`. Add a new concept only if none fits, with a one-sentence definition.
- **Size:** an item should be assessable within one module.

## Ids

- **Format.** `<KA>-<major>.<minor>`.
- **Choosing an id.** Group related items under a major number, and take the next free minor number. Gaps are fine.
- **Ids never change.** If an item's meaning changes completely, deprecate it and create a new one:
  ```yaml
  status: deprecated
  replaced_by: [SWE-3.4, SWE-3.5]
  ```

## Life cycle

`draft` (being written), then `review` (ready for the public review window), then `stable` (released), and finally `deprecated` (kept for reference). Only the release process moves items to `stable`.
