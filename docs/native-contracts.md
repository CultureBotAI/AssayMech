# Native validation, tests and Pages on 1 January 2027

This assessment for [AssayMech #76](https://github.com/CultureBotAI/AssayMech/issues/76) and
[CLAW #1504](https://github.com/CultureBotAI/culturebotai-claw/issues/1504)
uses [AssayMech main](https://github.com/CultureBotAI/AssayMech/tree/275c9e727aae3228d7be9f07c0e3b6671c711e2d).
The [admission row](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/src/kg_microbe_fleet/fleet.yaml#L3009-L3111)
records the earlier empty repository. The fleet loader selects AssayMech only
for `vendored_sync`. The [admission verifier](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/src/kg_microbe_governance/consumer_admission.py#L181-L210)
protects that evidence. Use a separate current declaration for any future change.

## Reproduce the native checks

Use Python 3.13 and `uv sync --locked` with full history and the published review
sources. [Strict CI](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/.github/workflows/validate-strict.yaml#L1-L37)
runs the event-boundary check, `just check` and `just check-vendored` in that
order on pull requests, pushes and merge groups. A local `just check` alone
has no GitHub event boundary.

- [AssayRecord](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/src/assaymech/schema/assaymech.yaml#L71)
  is the root. [Validation and tests](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/justfile#L6-L25)
  provide a standalone `just validate-schema` recipe. The aggregate
  gate runs lint, `just validate` (records and linked history),
  [the seed audit](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/justfile#L36-L37)
  and `just test` (`uv run --locked pytest -q`). Both schema checks passed. The gate validated 12 records, audited 17 sources and passed 383 tests with three skips.
- For a negative control, add `"unknown_field": true` at the top level of
  a disposable copy of `data/assays/catalase-test.yaml`. On the same checkout, `just validate` exited 1 and identified the unexpected field.
  Restore the file. The [recursive negative fixtures](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/tests/test_native.py#L70-L90)
  also exercise nested objects.
- [Site recipes](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/justfile#L39-L44)
  build and check the catalogue. [Pages](https://github.com/CultureBotAI/AssayMech/blob/275c9e727aae3228d7be9f07c0e3b6671c711e2d/.github/workflows/pages.yaml#L38-L62)
  calls the site module, its `--check` mode and `pytest -q tests/test_site.py`.
  The review artifact and conditional Pages package both upload **`build/site`**.
  Only an enabled main push or an enabled main dispatch with deployment requested
  can reach publication.

## Current evidence for shared checks

| Candidate | Observed result | Remaining work for a shared declaration |
| --- | --- | --- |
| `strict_validation` | The native closed-schema gate meets the [validation criterion](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/docs/guides/MECH_STANDARD.md#L49-L50) on this revision. | Bind the shared runner to `just validate` and verify propagation of both exits. Keep the event and source checks in CI. |
| `testing` | The same standard calls for a suite in CI. The native gate invokes the suite through `just test`. | Exercise the fleet runner with this command and a failing test in a disposable checkout. |
| `schema_sync` | Both native schemas load. | Demonstrate generation and a clean comparison before claiming synchronization. |
| `build_coordination` and `documentation` | The native build and static verification pass. | Map the separate build and check commands to the shared workflow and verify the output directory. |
| `site_contract` | [CLAW HTML checker](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/src/kg_microbe_site/contract.py#L415) reported zero findings on 14 HTML pages. Removing `tree.html` from a copy produced 13 broken references. | Set `site_path` to `build/site` and exercise the fleet invocation on the actual upload. |
| `page_budgets` | [CLAW measurement](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/src/kg_microbe_pages/budgets.py#L166) found 43 files and 530,930 bytes. A one-file test limit failed as expected. The measurement sets no production budget. | Choose reviewed limits and provide [both site and budget paths](https://github.com/CultureBotAI/culturebotai-claw/blob/05b96738125f2a99c3634332498c2cbada15e9fc/src/kg_microbe_fleet/fleet.yaml#L155-L162). |

The shared HTML and size checks above use CLAW main at the linked revision
directly against the native build. This assessment changes no installed
dependency, admission record or fleet setting.
