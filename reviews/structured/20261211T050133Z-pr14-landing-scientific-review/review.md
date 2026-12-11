# PR 14 scientific review of the ten assay measurement graphs

- Review: 20261211T050133Z-pr14-landing-scientific-review
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-11T04:54:17Z
- Finished UTC: 2026-12-11T05:01:33Z
- Reviewer: Codex PR 14 landing review team (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 27 directed edges have source support within their recorded limits. The urease evidence needs the current ASM document URL and its original PDF fingerprint.

## Scope And Provenance

All ten assay records changed by PR 14 at a676f282a2856c5a6f0dddea73e93f9ff9a9eecb

Selection: All ten maintained record files in data/assays, including an enumeration of ignored and hidden files. The twelve outcome classes and the Gram-stain phenotype retain their contextual roles in the bounded ontology inventory.
Coverage: full; 10 reviewed / 10 in the declared population.
Source: git_commit at Git base a676f282a2856c5a6f0dddea73e93f9ff9a9eecb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:ax17-extracted-feii-ferrozine | data/assays/ax17-extracted-feii-ferrozine.yaml | maintained | Oxalate-extracted Fe(II) ferrozine assay in Ax17 ferrihydrite cultures |
| AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml | maintained | Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and carotenoid assay |
| AssayMech:catalase-test | data/assays/catalase-test.yaml | maintained | catalase test |
| AssayMech:fusarium-intracellular-bi-tem-eds | data/assays/fusarium-intracellular-bi-tem-eds.yaml | maintained | TEM-EDS localization assay for intracellular Bi in Fusarium sp. BI |
| AssayMech:indole-test | data/assays/indole-test.yaml | maintained | indole test |
| AssayMech:methyl-red-test | data/assays/methyl-red-test.yaml | maintained | methyl red test |
| AssayMech:nd-bioleaching-icp-ms | data/assays/nd-bioleaching-icp-ms.yaml | maintained | ICP-MS assay of Nd in synthetic-phosphate bioleachate |
| AssayMech:oxidase-test | data/assays/oxidase-test.yaml | maintained | oxidase test |
| AssayMech:urease-test | data/assays/urease-test.yaml | maintained | urease test |
| AssayMech:voges-proskauer-test | data/assays/voges-proskauer-test.yaml | maintained | Voges-Proskauer test |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native source-binding audit | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | All ten records passed. |
| Governed file comparison | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | All 22 files matched the immutable pin. |

## Scientific And Domain Assessments

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine.

The ferrozine measurement covers extracted Fe(II). Matched controls constrain its interpretation.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

Chromatographic retention and optical spectra support pigment identification. Conversion to per-cell yield is unspecified.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:catalase-test.

Peroxide decomposition accounts for the oxygen bubbles.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:fusarium-intracellular-bi-tem-eds.

The electron microscopy and elemental signal support localized Bi. The beam includes adjacent material.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:indole-test.

Indole production and the colour reaction support the two directed edges.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:methyl-red-test.

Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent colour response.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:nd-bioleaching-icp-ms.

The measured endpoint is Nd in filtered leachate from the reported mixed-phase material.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:oxidase-test.

The electron-transfer and dye response are conditional on the stated detection method and reading window.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:urease-test.

The alkalinity-dependent indicator change and the distinction between media are supported.

### Source support for the stated measurement endpoint

graph: supported. Targets: AssayMech:voges-proskauer-test.

Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent colour response.

### Reader access to the cited pages

provenance: concern. Targets: AssayMech:urease-test.

All six urease protocol citations use a retired publisher URL.

## Findings

### U1: Urease citations resolve to a retired publisher URL

minor / open / confirmed; issue key: urease-retired-publisher-url.

The chemistry is supported at the cited pages in the current ASM PDF. The submitted evidence URL returns HTTP 404 and its retained fingerprint identifies a text extraction.

## Recommended Actions And Acceptance Checks

### repair-url

Bind all reader-facing citations to the current ASM PDF using the native history writer.

- The cited PDF opens at the publisher and matches the catalogue fingerprint.
- An independent reader verifies the source pages and the prior history prefix.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| asm-catalase | https://asm.org/getContentAsset/f641969c-db2b-4cf3-8c7d-6ada429a9f79/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Catalase-Test-Protocol.pdf?language=en-US; pp. 1–3 | supports | Peroxide decomposition accounts for the oxygen bubbles. |
| asm-oxidase | https://asm.org/ASM/media/protocol-images/Oxidase-Test-Protocol.pdf?ext=.pdf; pp. 1–2 and 3–7 | supports | The electron-transfer and dye response are conditional on the stated detection method and reading window. |
| asm-mrvp | https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/methyl-red-and-voges-proskauer-test-protocols.pdf; pp. 2–6 | supports | Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent colour response. |
| asm-indole | https://asm.org/getContentAsset/e2c55ea1-d5c0-43e1-bfaf-66d2715c1e21/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Indole-Test-Protocol.pdf?language=en-US; pp. 1–3 | supports | Indole production and the colour reaction support the two directed edges. |
| asm-urease | https://asm.org/getcontentasset/52f3914a-878d-473b-bbdf-9d914f0cd940/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/urease-test-protocol.pdf?language=en-US; pp. 1–4 | supports | The alkalinity-dependent indicator change and the distinction between media are supported. |
| sklute2023 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1272245/full; Methods §2 and Results §3 | supports | The ferrozine measurement covers extracted Fe(II). Matched controls constrain its interpretation. |
| marecos2025 | https://www.nature.com/articles/s42003-025-08061-4; Methods §16 | supports | The measured endpoint is Nd in filtered leachate from the reported mixed-phase material. |
| dodge2005 | https://pmc.ncbi.nlm.nih.gov/articles/PMC546758/; PMC546758 §§7 and 15 | supports | The electron microscopy and elemental signal support localized Bi. The beam includes adjacent material. |
| chen-2023-pmc10443036 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; §§2.2 and 4.3, figures 3 and 5 | supports | Chromatographic retention and optical spectra support pigment identification. Conversion to per-cell yield is unspecified. |
| retired-url | https://asm.org/getattachment/ac4fe214-106d-407c-b6c6-e3bb49ac6ffb/urease-test-protocol-3223.pdf | supports | Direct retrieval of the URL in the submitted record returned HTTP 404. |
| upstream | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json | supports | Checked the exact original byte hashes and all retained locators in METPO and the four pinned CMM records. |
| validation | https://github.com/CultureBotAI/AssayMech/actions/runs/48710413644 | supports | The original PR revision passed strict validation. The native source audit reports ten records, 22 ontology rows, fifteen sources and four CMM links. Local vendored verification confirmed 22 files. |

## Limits And Additional Notes

- The evidence review covers assay identity, measurement and readout. Instrument performance and experimental values were not independently remeasured.
- Shared-library get did not produce a result. Reviewers read the already cached materials after checking their content hashes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050133Z-pr14-landing-scientific-review
kind: batch
repository: CultureBotAI/AssayMech
title: PR 14 scientific review of the ten assay measurement graphs
started_at: '2026-12-11T04:54:17Z'
finished_at: '2026-12-11T05:01:33Z'
reviewer:
  identity: Codex PR 14 landing review team
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The reviewers inspected the submitted revision before making
    changes. They did not author the submitted records.
skill: lbnl-literature-and-db-access
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 27 directed edges have source support within their recorded limits. The
  urease evidence needs the current ASM document URL and its original PDF fingerprint.
source:
  git_revision: a676f282a2856c5a6f0dddea73e93f9ff9a9eecb
  state: git_commit
  inputs:
  - path: curation/metpo-role-inventory.json
    sha256: 2afe339ede1088e2d51f6c0aa80929f9917dfbacc03dd0b6ee8120b0f8afe2c5
    role: context
  - path: curation/seed-selection.json
    sha256: df880116cb741b4a53fecf9c201e55a9e72c1cbaf7d4bcf25c8938e356231172
    role: context
  - path: curation/source-catalogue.json
    sha256: 55c45622a1a3a5c9a830c6d35db1c43fd3709dcebd9a427cefbb62ef1777ec04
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
    sha256: 1650387d29ff1cb346a45a763b1a6887bd88dc4f2f0397e5698040805d6b425e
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
    sha256: 4cd62ca677ab71b31f6ae16120a8b192b0c4d00dae64ab88408ca7cae85ad069
    role: target
  - path: data/assays/catalase-test.yaml
    sha256: ca1dda9065b8e99eef95fea73e36969884ccb83f03e91317e3282f742a1f522d
    role: target
  - path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
    sha256: 74b072056a4aeeae18fca0fe3b9ed7a2b625302b2a452194e990b4630191263c
    role: target
  - path: data/assays/indole-test.yaml
    sha256: 75c0d3de279d6957dbdae2b9ab0053ec9563ce2f176ec241f1a4e1184806d3b0
    role: target
  - path: data/assays/methyl-red-test.yaml
    sha256: 566b411658b535acecd8293e18417b65401367f3da4d410a79fb743b585909e5
    role: target
  - path: data/assays/nd-bioleaching-icp-ms.yaml
    sha256: 124886bc82343e43afd484db60a0bdf91c4e65f7739aaf98b1684be2bd865361
    role: target
  - path: data/assays/oxidase-test.yaml
    sha256: 21ecc1f3db6db0352d8507857f306f524b51e2d5d56bc6e690f5ef404e1d1db3
    role: target
  - path: data/assays/urease-test.yaml
    sha256: 53abc8aa6a99836ad5747b1fc7306ff4fcc4c414afc7449c610059d707b2bff0
    role: target
  - path: data/assays/voges-proskauer-test.yaml
    sha256: 0910293e39e897bfa7435481ac5421cbbd3793859102a47499af607349cb2a95
    role: target
  - path: docs/record-review-profile.md
    sha256: be834e43f9daf332093c830a7b61c2f2237ca32dc8b6118e7a8105af154baf61
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 5568a816660b6e278619bda7a854add8742ce0d2abde0064a1e712903ebf279c
    role: context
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
- target_id: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
  label: Acetone-methanol extraction reversed-phase HPLC-DAD bacteriochlorophyll and
    carotenoid assay
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:catalase-test
  path: data/assays/catalase-test.yaml
  label: catalase test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/catalase-test.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:fusarium-intracellular-bi-tem-eds
  path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
  label: TEM-EDS localization assay for intracellular Bi in Fusarium sp. BI
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:indole-test
  path: data/assays/indole-test.yaml
  label: indole test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/indole-test.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:methyl-red-test
  path: data/assays/methyl-red-test.yaml
  label: methyl red test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/methyl-red-test.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:nd-bioleaching-icp-ms
  path: data/assays/nd-bioleaching-icp-ms.yaml
  label: ICP-MS assay of Nd in synthetic-phosphate bioleachate
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nd-bioleaching-icp-ms.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:oxidase-test
  path: data/assays/oxidase-test.yaml
  label: oxidase test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/oxidase-test.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:urease-test
  path: data/assays/urease-test.yaml
  label: urease test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/urease-test.yaml
    role: native maintained assay definition and graph
- target_id: AssayMech:voges-proskauer-test
  path: data/assays/voges-proskauer-test.yaml
  label: Voges-Proskauer test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/voges-proskauer-test.yaml
    role: native maintained assay definition and graph
scope:
  description: All ten assay records changed by PR 14 at a676f282a2856c5a6f0dddea73e93f9ff9a9eecb
  selection: All ten maintained record files in data/assays, including an enumeration
    of ignored and hidden files. The twelve outcome classes and the Gram-stain phenotype
    retain their contextual roles in the bounded ontology inventory.
  coverage: full
  population_size: 10
  reviewed_target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
checks:
- check_id: source-audit
  name: Native source-binding audit
  status: passed
  required: true
  summary: All ten records passed.
  command: just audit-seed
  exit_code: 0
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - validation
- check_id: governance
  name: Governed file comparison
  status: passed
  required: true
  summary: All 22 files matched the immutable pin.
  command: just check-vendored
  exit_code: 0
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - validation
evidence:
- evidence_id: asm-catalase
  kind: primary_source
  reference: https://asm.org/getContentAsset/f641969c-db2b-4cf3-8c7d-6ada429a9f79/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Catalase-Test-Protocol.pdf?language=en-US
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Peroxide decomposition accounts for the oxygen bubbles.
  locator: pp. 1–3
  snapshot_sha256: 04ba7b44253b064c1c8eac9a796940af4aafe01a464f6036dfb409a2e76e1951
- evidence_id: asm-oxidase
  kind: primary_source
  reference: https://asm.org/ASM/media/protocol-images/Oxidase-Test-Protocol.pdf?ext=.pdf
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The electron-transfer and dye response are conditional on the stated detection
    method and reading window.
  locator: pp. 1–2 and 3–7
  snapshot_sha256: 046e88e69e99713c370e98beddd0fedce2e89a4c44de8f1241879e7e42ddd96f
- evidence_id: asm-mrvp
  kind: primary_source
  reference: https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/methyl-red-and-voges-proskauer-test-protocols.pdf
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent
    colour response.
  locator: pp. 2–6
  snapshot_sha256: da2cdb7fcabc748c944d3851382972ed028f86e8860b5e477eb2d39c243077b0
- evidence_id: asm-indole
  kind: primary_source
  reference: https://asm.org/getContentAsset/e2c55ea1-d5c0-43e1-bfaf-66d2715c1e21/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Indole-Test-Protocol.pdf?language=en-US
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Indole production and the colour reaction support the two directed edges.
  locator: pp. 1–3
  snapshot_sha256: 277abec5a5552fcbb8bb35c6382eb5bd043ee89614f92da116e925876722b56b
- evidence_id: asm-urease
  kind: primary_source
  reference: https://asm.org/getcontentasset/52f3914a-878d-473b-bbdf-9d914f0cd940/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/urease-test-protocol.pdf?language=en-US
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The alkalinity-dependent indicator change and the distinction between media
    are supported.
  locator: pp. 1–4
  snapshot_sha256: a2df3840c8eebbc3798149599d398ba3a64d6229975f0d9be396fa2ad7cd3520
- evidence_id: sklute2023
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1272245/full
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The ferrozine measurement covers extracted Fe(II). Matched controls constrain
    its interpretation.
  locator: Methods §2 and Results §3
  snapshot_sha256: ae6a5be1b49ab7b40cff0a901e7d66262d4944a3bb35a94761323c5b0d07b039
- evidence_id: marecos2025
  kind: primary_source
  reference: https://www.nature.com/articles/s42003-025-08061-4
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The measured endpoint is Nd in filtered leachate from the reported mixed-phase
    material.
  locator: Methods §16
  snapshot_sha256: 4156dc4a3e2691c29a2003a2a17c812c2bc7e762e44841333d0615babec61eb3
- evidence_id: dodge2005
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC546758/
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The electron microscopy and elemental signal support localized Bi. The
    beam includes adjacent material.
  locator: PMC546758 §§7 and 15
  snapshot_sha256: 21681a548f63bb9a7953504c27dfd351d455368724c1e58a07033268908eb8b3
- evidence_id: chen-2023-pmc10443036
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Chromatographic retention and optical spectra support pigment identification.
    Conversion to per-cell yield is unspecified.
  locator: §§2.2 and 4.3, figures 3 and 5
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: retired-url
  kind: primary_source
  reference: https://asm.org/getattachment/ac4fe214-106d-407c-b6c6-e3bb49ac6ffb/urease-test-protocol-3223.pdf
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Direct retrieval of the URL in the submitted record returned HTTP 404.
- evidence_id: upstream
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: Checked the exact original byte hashes and all retained locators in METPO
    and the four pinned CMM records.
- evidence_id: validation
  kind: validation
  reference: https://github.com/CultureBotAI/AssayMech/actions/runs/48710413644
  accessed_at: '2026-12-11T05:01:33Z'
  support: supports
  summary: The original PR revision passed strict validation. The native source audit
    reports ten records, 22 ontology rows, fifteen sources and four CMM links. Local
    vendored verification confirmed 22 files.
assessments:
- assessment_id: graph-ax17-extracted-feii-ferrozine
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: The ferrozine measurement covers extracted Fe(II). Matched controls constrain
    its interpretation.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  evidence_ids:
  - sklute2023
  - upstream
- assessment_id: graph-bacteriochlorophyll-carotenoid-hplc-pigment-assay
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: Chromatographic retention and optical spectra support pigment identification.
    Conversion to per-cell yield is unspecified.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - chen-2023-pmc10443036
  - upstream
- assessment_id: graph-catalase-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: Peroxide decomposition accounts for the oxygen bubbles.
  target_ids:
  - AssayMech:catalase-test
  evidence_ids:
  - asm-catalase
  - upstream
- assessment_id: graph-fusarium-intracellular-bi-tem-eds
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: The electron microscopy and elemental signal support localized Bi. The
    beam includes adjacent material.
  target_ids:
  - AssayMech:fusarium-intracellular-bi-tem-eds
  evidence_ids:
  - dodge2005
  - upstream
- assessment_id: graph-indole-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: Indole production and the colour reaction support the two directed edges.
  target_ids:
  - AssayMech:indole-test
  evidence_ids:
  - asm-indole
  - upstream
- assessment_id: graph-methyl-red-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent
    colour response.
  target_ids:
  - AssayMech:methyl-red-test
  evidence_ids:
  - asm-mrvp
  - upstream
- assessment_id: graph-nd-bioleaching-icp-ms
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: The measured endpoint is Nd in filtered leachate from the reported mixed-phase
    material.
  target_ids:
  - AssayMech:nd-bioleaching-icp-ms
  evidence_ids:
  - marecos2025
  - upstream
- assessment_id: graph-oxidase-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: The electron-transfer and dye response are conditional on the stated detection
    method and reading window.
  target_ids:
  - AssayMech:oxidase-test
  evidence_ids:
  - asm-oxidase
  - upstream
- assessment_id: graph-urease-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: The alkalinity-dependent indicator change and the distinction between media
    are supported.
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - asm-urease
  - upstream
- assessment_id: graph-voges-proskauer-test
  area: graph
  topic: Source support for the stated measurement endpoint
  outcome: supported
  summary: Methyl red reports acidification. The VP reaction reports a distinct acetoin-dependent
    colour response.
  target_ids:
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - asm-mrvp
  - upstream
- assessment_id: urease-link
  area: provenance
  topic: Reader access to the cited pages
  outcome: concern
  summary: All six urease protocol citations use a retired publisher URL.
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - retired-url
  - asm-urease
findings:
- finding_id: U1
  issue_key: urease-retired-publisher-url
  category: provenance
  severity: minor
  status: open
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
  - retired-url
  - asm-urease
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
actions:
- action_id: repair-url
  description: Bind all reader-facing citations to the current ASM PDF using the native
    history writer.
  finding_ids:
  - U1
  target_ids:
  - AssayMech:urease-test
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
  acceptance_checks:
  - The cited PDF opens at the publisher and matches the catalogue fingerprint.
  - An independent reader verifies the source pages and the prior history prefix.
limitations:
- The evidence review covers assay identity, measurement and readout. Instrument performance
  and experimental values were not independently remeasured.
- Shared-library get did not produce a result. Reviewers read the already cached materials
  after checking their content hashes.
```
