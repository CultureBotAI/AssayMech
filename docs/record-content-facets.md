# Find records by the metadata they contain

Use **Filter by record content** on the complete catalogue. Filters combine with the text search, category and record kind. Each row repeats the same features under the record name. Expand **Record content legend** for the signs and abbreviations. The URL preserves a filter combination, and Reset returns focus to search.

| Feature | Detail-page source | Recorded | Not recorded |
| --- | --- | ---: | ---: |
| Linked records | A linked entry in scoped relationships | 3 | 9 |
| Ontology groundings | An entry under Ontology groundings | 11 | 1 |
| Record evidence with publication links | A DOI, PubMed or PMC link in Record evidence | 4 | 8 |
| Record evidence with a source licence | A named source licence in at least one Record evidence entry | 11 | 1 |

These counts cover 12 source records at `90167c7a`. Each of the four metadata fields is assessed from a validated full record, so this release has no unassessed or inapplicable rows. A negative describes the published entry. All twelve have record evidence and documented gaps; neither is used as a varying facet.

The profile and predicates live in `src/assaymech/content_facets.py`. The shared component's Git pin and hashes are in `src/assaymech/claw_facets`. Refresh from a full CLAW commit with its `facets.py refresh --claw CHECKOUT --revision FULL_SHA --dest src/assaymech/claw_facets` command. The native build verifies that release before writing the site.

Recount the source with `uv run python scripts/adhoc/profile_record_content.py data/assays`. Add `--site build/site` in an environment with Playwright and Chrome for the full table, compound-query, bookmark, mobile, keyboard and record-link checks.
