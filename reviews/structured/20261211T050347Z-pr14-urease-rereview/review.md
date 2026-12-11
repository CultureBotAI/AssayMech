# Independent verification of the repaired urease citation

- Review: 20261211T050347Z-pr14-urease-rereview
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-11T05:02:00Z
- Finished UTC: 2026-12-11T05:03:47Z
- Reviewer: Codex independent PR 14 remediation reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected references, catalogue and projection lead to the ASM publisher PDF. Pages 1–4 support the reviewed detection principle. The original history and all noncitation record values are preserved.

## Scope And Provenance

The corrected urease record, source and curation history at 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd

Selection: The single record affected by the citation finding from the ten-record review.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:urease-test | data/assays/urease-test.yaml | maintained | urease test |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Record and history validation | passed | True | AssayMech:urease-test | Ten records validated. |
| Source-binding audit | passed | True | AssayMech:urease-test | The fifteen sources bound successfully. |

## Scientific And Domain Assessments

### Publisher citation and assay interpretation

evidence: supported. Targets: AssayMech:urease-test.

The six evidence items cite a retrievable PDF. Its pages 1–4 support the scoped chemistry, indicator and limitations.

## Findings

### U1: Urease citations resolve to a retired publisher URL

minor / resolved / confirmed; issue key: urease-retired-publisher-url.

The chemistry is supported at the cited pages in the current ASM PDF. The submitted evidence URL returns HTTP 404 and its retained fingerprint identifies a text extraction.

Disposition: The six repaired references resolve to an original ASM PDF with the recorded size and digest. Its cited pages support the indicator and medium-specific interpretation. The prior curation history is preserved.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| publisher-pdf | https://asm.org/getcontentasset/52f3914a-878d-473b-bbdf-9d914f0cd940/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/urease-test-protocol.pdf; PDF pages 1–4 | supports | The independent reviewer retrieved the seven-page document, checked its author and identity, and inspected the pages on urea hydrolysis, medium alkalinity and the indicator response. |
| record-diff | 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd:data/assays/urease-test.yaml | supports | Direct comparison to the submitted revision identified exactly six evidence URL replacements plus the matching history append. |
| gates | 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd | supports | The independent reviewer passed the focused 96-test suite. Native record validation and the source-binding audit passed. |

## Limits And Additional Notes

- The scope is the urease detection principle and its citation. This review does not measure assay performance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050347Z-pr14-urease-rereview
kind: record
repository: CultureBotAI/AssayMech
title: Independent verification of the repaired urease citation
started_at: '2026-12-11T05:02:00Z'
finished_at: '2026-12-11T05:03:47Z'
reviewer:
  identity: Codex independent PR 14 remediation reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The reviewer performed the operational-assay review and did
    not author the urease record, its repair, the schema fixes or the regression tests.
skill: lbnl-literature-and-db-access
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The corrected references, catalogue and projection lead to the ASM publisher
  PDF. Pages 1–4 support the reviewed detection principle. The original history and
  all noncitation record values are preserved.
source:
  git_revision: 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd
  state: git_commit
  inputs:
  - path: curation/source-catalogue.json
    sha256: fb1c9cc0f31eeb242f4eb1c3019a95df13edfedcd228529037fa7e9e00bd8fab
    role: context
  - path: curation/sources/asm-urease.json
    sha256: 8647daa0ca11ff8a495a0caa58dc85c5ab707661579c954c3ec67be0d956936f
    role: context
  - path: curation/sources/metpo.json
    sha256: f93fff8fe0ae89f12d3fc37136883e866307e16d5e103221178bd14a4a4a0ab9
    role: context
  - path: data/assays/urease-test.yaml
    sha256: bc9464c08e0fdc7a128a35b858aa7e2ee504441e349f53c863546ffdb3afdd14
    role: target
  - path: docs/causal-graphs.md
    sha256: 6dac9d08014333e749486f91122d987d30d5a3ed4ffbbe9a2890ac5570bf8faa
    role: context
  - path: docs/record-review-profile.md
    sha256: be834e43f9daf332093c830a7b61c2f2237ca32dc8b6118e7a8105af154baf61
    role: context
  - path: history/records/urease-test/2026-11-09T023832Z-assay-stream-c-0fe536.yaml
    sha256: 8721d5bd861351964ed3f812f1935ceb92703a6c8c7502e8e03bb97532a13d4e
    role: context
  - path: history/records/urease-test/2026-12-10T083417Z-codex-assay-causal-7aa166.yaml
    sha256: 71f6c5e1eba8af71fb992c6b8b92217e297e2b9c2eeeab4c40eec842241537f4
    role: context
  - path: history/records/urease-test/2026-12-11T050128Z-codex-pr14-review-f5abe4.yaml
    sha256: 9e17807ca9fff798ba07ccb29db8a5739d7b647369bd5df59139b81fbae063c1
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: ea06674cf3996881ebec0b7ac6f60128673a6d7585e225a2a18d6edc3a9fc58b
    role: context
targets:
- target_id: AssayMech:urease-test
  path: data/assays/urease-test.yaml
  label: urease test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/urease-test.yaml
    role: native maintained assay definition and graph
scope:
  description: The corrected urease record, source and curation history at 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd
  selection: The single record affected by the citation finding from the ten-record
    review.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - AssayMech:urease-test
evidence:
- evidence_id: publisher-pdf
  kind: primary_source
  reference: https://asm.org/getcontentasset/52f3914a-878d-473b-bbdf-9d914f0cd940/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/urease-test-protocol.pdf
  accessed_at: '2026-12-11T05:03:47Z'
  support: supports
  summary: The independent reviewer retrieved the seven-page document, checked its
    author and identity, and inspected the pages on urea hydrolysis, medium alkalinity
    and the indicator response.
  locator: PDF pages 1–4
  snapshot_sha256: a2df3840c8eebbc3798149599d398ba3a64d6229975f0d9be396fa2ad7cd3520
- evidence_id: record-diff
  kind: record_content
  reference: 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd:data/assays/urease-test.yaml
  accessed_at: '2026-12-11T05:03:47Z'
  support: supports
  summary: Direct comparison to the submitted revision identified exactly six evidence
    URL replacements plus the matching history append.
- evidence_id: gates
  kind: validation
  reference: 124ed4b073b923f7b4f1f7e40d43d25124a5c9bd
  accessed_at: '2026-12-11T05:03:47Z'
  support: supports
  summary: The independent reviewer passed the focused 96-test suite. Native record
    validation and the source-binding audit passed.
checks:
- check_id: native
  name: Record and history validation
  required: true
  status: passed
  command: just validate
  exit_code: 0
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - gates
  summary: Ten records validated.
- check_id: binding
  name: Source-binding audit
  required: true
  status: passed
  command: just audit-seed
  exit_code: 0
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - gates
  summary: The fifteen sources bound successfully.
assessments:
- assessment_id: urease-support
  area: evidence
  topic: Publisher citation and assay interpretation
  outcome: supported
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - publisher-pdf
  - record-diff
  summary: The six evidence items cite a retrievable PDF. Its pages 1–4 support the
    scoped chemistry, indicator and limitations.
findings:
- finding_id: U1
  issue_key: urease-retired-publisher-url
  category: provenance
  severity: minor
  status: resolved
  certainty: confirmed
  title: Urease citations resolve to a retired publisher URL
  description: The chemistry is supported at the cited pages in the current ASM PDF.
    The submitted evidence URL returns HTTP 404 and its retained fingerprint identifies
    a text extraction.
  target_ids:
  - AssayMech:urease-test
  field_paths:
  - evidence[*].reference
  - causal_graph.edges[*].evidence[*].reference
  evidence_ids:
  - publisher-pdf
  - record-diff
  - gates
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/urease-test.yaml
    role: Maintained source or evidence binding
  - repository: CultureBotAI/AssayMech
    path: curation/sources/asm-urease.json
    role: Maintained source or evidence binding
  - repository: CultureBotAI/AssayMech
    path: curation/source-catalogue.json
    role: Maintained source or evidence binding
  external_issues:
  - https://github.com/CultureBotAI/AssayMech/issues/46
  previous_occurrences:
  - repository: CultureBotAI/AssayMech
    review_id: 20261211T050133Z-pr14-landing-scientific-review
    finding_id: U1
  disposition_reason: The six repaired references resolve to an original ASM PDF with
    the recorded size and digest. Its cited pages support the indicator and medium-specific
    interpretation. The prior curation history is preserved.
actions: []
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261211T050133Z-pr14-landing-scientific-review
  relationship: Resolves the single urease source-access finding identified on the
    submitted PR head.
limitations:
- The scope is the urease detection principle and its citation. This review does not
  measure assay performance.
```
