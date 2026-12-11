# Historical independent review of operational graph study binding at the main merge

- Review: 20261211T035646Z-operational-graph-study-binding-initial
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-11T03:51:00Z
- Finished UTC: 2026-12-11T03:56:46Z
- Reviewer: Codex independent causal-graph reviewer (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: false

## Summary

Historical review of merge1764dec, preserving the original confirmed M1 failure before its later correction. Source audit accepts an undeclared retained study on an Ax17 causal edge. This is a technical study-binding assessment, not a reassessment of scientific support.

## Scope And Provenance

The concrete Ax17 operational-graph study-binding failure at immutable merge revision1764dec; other corpus records and catalogue entries are context for the full audit replay.

Selection: One exact reproduced operational graph failure; source binding only.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1764dec000038d1ece008bff83568c85c64158ec.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:ax17-extracted-feii-ferrozine | data/assays/ax17-extracted-feii-ferrozine.yaml | maintained | Oxalate-extracted Fe(II) ferrozine assay in Ax17 ferrihydrite cultures |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Pre-fix source regression suite | passed | True | AssayMech:ax17-extracted-feii-ferrozine | Independent pre-fix suite passed60tests. |
| Undeclared operational edge source rejection | failed | False | AssayMech:ax17-extracted-feii-ferrozine | The historical audit unexpectedly accepted unrelated retained study evidence; this is the confirmed finding. |

## Scientific And Domain Assessments

### Operational causal-edge study allowlist

evidence: concern. Targets: AssayMech:ax17-extracted-feii-ferrozine.

Per-study restrictions do not reach causal edges, so generic source existence incorrectly suffices for this field.

## Findings

### M1: Operational graph evidence bypasses the declared-study allowlist

minor / open / confirmed; issue key: operational-graph-study-binding.

The merged source audit accepts an unrelated but retained study on an operational causal edge. Existing curated edges are not alleged unsupported; the defect is the missing per-assay study-binding guard and graph-only secondary-source use accounting.

## Recommended Actions And Acceptance Checks

### A1

Extend operational declared-study restrictions and secondary-use accounting to every causal edge.

- Reject unrelated retained study evidence on an operational edge.
- Accept explicitly declared secondary study evidence used only by an edge.
- Regression tests pass with the guard and fail in a fresh-process mutation without it.
- Re-review the exact fixed revision and retain the finding lineage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| merge-code | src/assaymech/seed_audit.py; audit operational branch and used_op_refs accounting | supports | At the merge revision, operational primary/secondary allowlisting covers record, method, measurement and controls but omits graph edges. |
| replay | .temp/causal-graphs-20261211-main-sync/reviewer/historical-M1-replay.json | supports | A fresh read-only replay loaded the exact merge revision source and all original data/projections. Baseline audit passed. Substituting Nd/Marecos evidence onto Ax17 reduced_iron also passed native validation and source audit, confirming the missing edge guard. |
| contract | docs/seed-provenance.md; Offline checks and their limits | supports | The source audit documents rejection of unrelated valid study citations while scientific entailment remains a separate manual review. |
| issue40 | https://github.com/CultureBotAI/AssayMech/issues/40 | supports | The published issue retains stable key operational-graph-study-binding, the reproduced defect and concrete acceptance checks. |
| source-tests | uv run --locked pytest -q tests/test_seed_evidence.py | supports | Independent pre-fix source test run passed 60 tests, showing the existing suite did not cover this integration failure. |

## Limits And Additional Notes

- This is an intentionally historical review of1764dec; it does not describe the current corrected worktree.
- The reviewed target is the reproduced Ax17 failure, not a sample-based claim about all scientific records.
- No primary-source entailment was reassessed for this technical finding; existing scientific reviews remain authoritative for their declared scopes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T035646Z-operational-graph-study-binding-initial
kind: record
repository: CultureBotAI/AssayMech
title: Historical independent review of operational graph study binding at the main
  merge
started_at: '2026-12-11T03:51:00Z'
finished_at: '2026-12-11T03:56:46Z'
reviewer:
  identity: Codex independent causal-graph reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: Reviewer did not author the merge, source-audit changes, regression
    tests or scientific record edits; independently reproduced the defect without
    modifying maintained files.
skill: .claude/skills/curate-assay/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: false
summary: Historical review of merge1764dec, preserving the original confirmed M1 failure
  before its later correction. Source audit accepts an undeclared retained study on
  an Ax17 causal edge. This is a technical study-binding assessment, not a reassessment
  of scientific support.
source:
  git_revision: 1764dec000038d1ece008bff83568c85c64158ec
  state: git_commit
  inputs:
  - path: curation/metpo-role-inventory.json
    sha256: 2afe339ede1088e2d51f6c0aa80929f9917dfbacc03dd0b6ee8120b0f8afe2c5
    role: context
  - path: curation/seed-selection.json
    sha256: df880116cb741b4a53fecf9c201e55a9e72c1cbaf7d4bcf25c8938e356231172
    role: context
  - path: curation/source-catalogue.json
    sha256: 4fcd02727f1682ac7afaa9a726a9c8a0e8b467400e37d2bf6c649d6f478c2ddf
    role: context
  - path: curation/sources/asm-catalase.json
    sha256: ecde7466d90368297d0d0d0a3b5588de4d790adba1e7deaa74a9d419e8e64511
    role: context
  - path: curation/sources/asm-indole.json
    sha256: 747c794c399cfb6e34e054295b1e50e6ecb9ae93d881ae450ffe7ad975672b2e
    role: context
  - path: curation/sources/asm-mrvp.json
    sha256: 2ff3151092d2f382c29f82e211c67af215ed7a608c9bfc44d9e843825ee4acc6
    role: context
  - path: curation/sources/asm-oxidase.json
    sha256: 3ba40126ce1a1cf2a61e6c0f12147e129e622f4f80ddef128c2e1ef6fd0d1b2b
    role: context
  - path: curation/sources/asm-urease.json
    sha256: f9060799da083a11724a9656df24b014d13f9404ebada8db0cfbeabe652a8212
    role: context
  - path: curation/sources/chen-2023-pmc10443036.json
    sha256: 3092af697d31f47b4a822d86877f9439da32ad498d075264d0eb9b3c84219b19
    role: context
  - path: curation/sources/cmm-bismuth.json
    sha256: b4003813be7ab2cc6ce4ee50e3cdd5e559629de562ddedd386330fc47ee0e745
    role: context
  - path: curation/sources/cmm-ferrihydrite.json
    sha256: 86a3b386236c3c69711d68d8b3a51ee215a9926c0a0cc17b626710bb845673c5
    role: context
  - path: curation/sources/cmm-iron.json
    sha256: 5804ac25875e1132c98c84d01b1d201cab6f3d526060f43f2cacf48c345fa9cc
    role: context
  - path: curation/sources/cmm-neodymium.json
    sha256: 0ae1e3f8bc6f48886edd41f6d32a59e8a5a5061f5531abae65fdfc8df76c4b23
    role: context
  - path: curation/sources/dodge2005.json
    sha256: 04c71e3ebe2a26f3fde9a06e7412a48cefac17efd5a525a7d6acbd96f4f9d5e1
    role: context
  - path: curation/sources/marecos2025.json
    sha256: f0ecc12ffbb70c9b23007bf07e2039e4ac025cd3ceb9dde7b82025f6f837c3c6
    role: context
  - path: curation/sources/marecos2025_data4.json
    sha256: 7736628b88257cc7605eda334f683686dc34e5d3eb85165d49b0110c1cb1afba
    role: context
  - path: curation/sources/metpo.json
    sha256: f93fff8fe0ae89f12d3fc37136883e866307e16d5e103221178bd14a4a4a0ab9
    role: context
  - path: curation/sources/sklute2023.json
    sha256: f1ce356d0bb89d87a9f22c941c5f4c59bc73b06f7ed7c4dd16ad303992d6c18e
    role: context
  - path: data/assays/ax17-extracted-feii-ferrozine.yaml
    sha256: 417b98dc614ecb8d3371c4814d72afa2fb8d1a85c3f1282029d0535dc5c71c95
    role: target
  - path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    sha256: 7cff1581cd977e5f4dd509ee789178c4ae6519b7fbc01b396422a3b675ffb08c
    role: context
  - path: data/assays/catalase-test.yaml
    sha256: ca1dda9065b8e99eef95fea73e36969884ccb83f03e91317e3282f742a1f522d
    role: context
  - path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
    sha256: 74b072056a4aeeae18fca0fe3b9ed7a2b625302b2a452194e990b4630191263c
    role: context
  - path: data/assays/indole-test.yaml
    sha256: 75c0d3de279d6957dbdae2b9ab0053ec9563ce2f176ec241f1a4e1184806d3b0
    role: context
  - path: data/assays/methyl-red-test.yaml
    sha256: 566b411658b535acecd8293e18417b65401367f3da4d410a79fb743b585909e5
    role: context
  - path: data/assays/nd-bioleaching-icp-ms.yaml
    sha256: 124886bc82343e43afd484db60a0bdf91c4e65f7739aaf98b1684be2bd865361
    role: context
  - path: data/assays/oxidase-test.yaml
    sha256: 21ecc1f3db6db0352d8507857f306f524b51e2d5d56bc6e690f5ef404e1d1db3
    role: context
  - path: data/assays/urease-test.yaml
    sha256: 53abc8aa6a99836ad5747b1fc7306ff4fcc4c414afc7449c610059d707b2bff0
    role: context
  - path: data/assays/voges-proskauer-test.yaml
    sha256: 0910293e39e897bfa7435481ac5421cbbd3793859102a47499af607349cb2a95
    role: context
  - path: docs/seed-provenance.md
    sha256: 68dcff504c8ba8061d4100e995dc51ebb231e99114fd49fcdd71940b748a5f2a
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 5568a816660b6e278619bda7a854add8742ce0d2abde0064a1e712903ebf279c
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: a4bf6838ee9153e457d5ada8702f83937a7713f4f3e79068038c4db022a23127
    role: context
  - path: src/assaymech/validate.py
    sha256: ced37a8093a53700618502404d6303463d1f788e536d45f3b02c547a923b1f3b
    role: context
  - path: tests/test_seed_evidence.py
    sha256: fe6cad43d38649d962994bd1be4f22d3f0a46d65bdd3d66576327929e05d4c7c
    role: context
scope:
  description: The concrete Ax17 operational-graph study-binding failure at immutable
    merge revision1764dec; other corpus records and catalogue entries are context
    for the full audit replay.
  selection: One exact reproduced operational graph failure; source binding only.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  exclusions: []
targets:
- target_id: AssayMech:ax17-extracted-feii-ferrozine
  path: data/assays/ax17-extracted-feii-ferrozine.yaml
  label: Oxalate-extracted Fe(II) ferrozine assay in Ax17 ferrihydrite cultures
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/ax17-extracted-feii-ferrozine.yaml
    role: native maintained assay definition and graph
checks:
- check_id: source-tests
  name: Pre-fix source regression suite
  status: passed
  required: true
  summary: Independent pre-fix suite passed60tests.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  command: uv run --locked pytest -q tests/test_seed_evidence.py
  exit_code: 0
  evidence_ids:
  - source-tests
- check_id: probe
  name: Undeclared operational edge source rejection
  status: failed
  required: false
  summary: The historical audit unexpectedly accepted unrelated retained study evidence;
    this is the confirmed finding.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  evidence_ids:
  - replay
evidence:
- evidence_id: merge-code
  kind: record_content
  reference: src/assaymech/seed_audit.py
  accessed_at: '2026-12-11T03:56:46Z'
  support: supports
  summary: At the merge revision, operational primary/secondary allowlisting covers
    record, method, measurement and controls but omits graph edges.
  locator: audit operational branch and used_op_refs accounting
- evidence_id: replay
  kind: validation
  reference: .temp/causal-graphs-20261211-main-sync/reviewer/historical-M1-replay.json
  accessed_at: '2026-12-11T03:56:46Z'
  support: supports
  summary: A fresh read-only replay loaded the exact merge revision source and all
    original data/projections. Baseline audit passed. Substituting Nd/Marecos evidence
    onto Ax17 reduced_iron also passed native validation and source audit, confirming
    the missing edge guard.
  snapshot_sha256: aa36eb09b067b8be2a7e1e5a9269da8110aff82d50412e6517881f86bfb60fed
- evidence_id: contract
  kind: record_content
  reference: docs/seed-provenance.md
  accessed_at: '2026-12-11T03:56:46Z'
  support: supports
  summary: The source audit documents rejection of unrelated valid study citations
    while scientific entailment remains a separate manual review.
  locator: Offline checks and their limits
- evidence_id: issue40
  kind: authority
  reference: https://github.com/CultureBotAI/AssayMech/issues/40
  accessed_at: '2026-12-11T03:56:46Z'
  support: supports
  summary: The published issue retains stable key operational-graph-study-binding,
    the reproduced defect and concrete acceptance checks.
- evidence_id: source-tests
  kind: validation
  reference: uv run --locked pytest -q tests/test_seed_evidence.py
  accessed_at: '2026-12-11T03:56:46Z'
  support: supports
  summary: Independent pre-fix source test run passed 60 tests, showing the existing
    suite did not cover this integration failure.
  snapshot_sha256: 27d693661dc3157db4028ecc9b2cce82675623ce2b47678d26bdf601907cc8b6
assessments:
- assessment_id: study-binding
  area: evidence
  topic: Operational causal-edge study allowlist
  outcome: concern
  summary: Per-study restrictions do not reach causal edges, so generic source existence
    incorrectly suffices for this field.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  evidence_ids:
  - merge-code
  - replay
  - contract
findings:
- finding_id: M1
  issue_key: operational-graph-study-binding
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Operational graph evidence bypasses the declared-study allowlist
  description: The merged source audit accepts an unrelated but retained study on
    an operational causal edge. Existing curated edges are not alleged unsupported;
    the defect is the missing per-assay study-binding guard and graph-only secondary-source
    use accounting.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  field_paths:
  - causal_graph.edges[*].evidence
  - curation/seed-selection.json#/operational_bindings/*/secondary_references
  evidence_ids:
  - merge-code
  - replay
  - contract
  - issue40
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: src/assaymech/seed_audit.py
    role: maintained source-binding implementation and regressions
  - repository: CultureBotAI/AssayMech
    path: tests/test_seed_evidence.py
    role: maintained source-binding implementation and regressions
  external_issues:
  - https://github.com/CultureBotAI/AssayMech/issues/40
actions:
- action_id: A1
  description: Extend operational declared-study restrictions and secondary-use accounting
    to every causal edge.
  finding_ids:
  - M1
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: src/assaymech/seed_audit.py
    role: maintained source-binding implementation and regressions
  - repository: CultureBotAI/AssayMech
    path: tests/test_seed_evidence.py
    role: maintained source-binding implementation and regressions
  acceptance_checks:
  - Reject unrelated retained study evidence on an operational edge.
  - Accept explicitly declared secondary study evidence used only by an edge.
  - Regression tests pass with the guard and fail in a fresh-process mutation without
    it.
  - Re-review the exact fixed revision and retain the finding lineage.
limitations:
- This is an intentionally historical review of1764dec; it does not describe the current
  corrected worktree.
- The reviewed target is the reproduced Ax17 failure, not a sample-based claim about
  all scientific records.
- No primary-source entailment was reassessed for this technical finding; existing
  scientific reviews remain authoritative for their declared scopes.
links:
- https://github.com/CultureBotAI/AssayMech/issues/40
tags:
- causal-graphs
- independent-review
- source-binding
```
