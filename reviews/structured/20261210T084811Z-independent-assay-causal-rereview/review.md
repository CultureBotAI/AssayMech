# Independent full-cohort re-review after assay protocol locator corrections

- Review: 20261210T084811Z-independent-assay-causal-rereview
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-10T08:43:57Z
- Finished UTC: 2026-12-10T08:48:11Z
- Reviewer: Codex independent causal-graph reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

At immutable revision 60229c96156a6355c5c004c0f30354f5a90157c7, all nine assay graphs and their 24 edges retain scientific support within their stated measurement limits. The three corrected records and two source projections were rechecked against ASM protocol pages; F1 is resolved with explicit predecessor lineage. Six other records are unchanged, and the three corrected graphs retain their original topology, mechanisms, conditions and scope. No open finding or new scientific or implementation defect was confirmed.

## Scope And Provenance

All nine native assay records and all 24 causal edges at the reviewed immutable revision. The initial full edge-by-edge scientific and implementation review is retained for unchanged content; this successor explicitly verifies all record differences, all retained source snapshot hashes, and the three affected records against the corrected primary-source coverage.

Selection: Complete data/assays/*.yaml inventory including ignored/hidden-file enumeration; no maintained record excluded.
Coverage: full; 9 reviewed / 9 in the declared population.
Source: git_commit at Git base 60229c96156a6355c5c004c0f30354f5a90157c7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:ax17-extracted-feii-ferrozine | data/assays/ax17-extracted-feii-ferrozine.yaml | maintained | Oxalate-extracted Fe(II) ferrozine assay in Ax17 ferrihydrite cultures |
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
| Native lint, schema, records, history, sources and tests | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Post-remediation just check completed with exit 0: 305 passed, 3 skipped. The skips are empty skill-frontmatter parameter sets at test lines 190, 195 and 201; native lint, validation, history and source audit passed. |
| Governed payload integrity | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Post-remediation just check-vendored completed with exit 0: all 22 governed artifacts match the immutable pin. |
| Built static graph projection | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Post-remediation just build-site and just check-site completed with exit 0: 9 records, 10 pages, all local links/fragments and bound hashes valid. |
| Original immutable METPO/CMM identities | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Exact identities were independently inspected in the initial review; all five pinned original source hashes and all corresponding record bindings remain unchanged. |
| Independent correction validation and graph/source tests | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Native validation/source audit passed; 45 focused tests passed. |

## Scientific And Domain Assessments

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine.

The graph preserves Ax17/ferrihydrite scope, extraction-defined Fe(II), filtration timing and background controls. It does not infer mineral phase from the readout.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:catalase-test.

Catalase-mediated peroxide decomposition produces oxygen, which gives the bubble readout. False positives and protocol dependence remain explicit.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:fusarium-intracellular-bi-tem-eds.

The graph conservatively begins with preparation of Bi-containing sections and ends with elemental detection in a TEM-selected region. It does not invent transport, Bi chemical speciation or unique polyphosphate binding.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:indole-test.

Tryptophanase-dependent indole production and acidic DMAB colour development are separated and specifically scoped to the Kovacs tube variant.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:methyl-red-test.

Acid production, buffered-medium acidification and methyl-red response are distinct steps. The graph does not assert that MR and VP outcomes must be inverse.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:nd-bioleaching-icp-ms.

The graph follows Mon2-derived leachate into the filtered and acid-diluted ICP-MS aliquot. It does not assign an unmeasured acid/ligand mechanism or call the endpoint intracellular uptake or percent recovery.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:oxidase-test.

The graph correctly routes electron transfer through cytochrome c before oxidation of TMPD. It does not equate the colour response with a quantitative respiration rate.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:urease-test.

Hydrolysis, ammonia generation, pH increase and phenol-red response form the supported conditional chain. Buffer dependence and concept status are retained.

### Conditional assay signal-generation mechanism

graph: supported. Targets: AssayMech:voges-proskauer-test.

Acetoin production, reagent-dependent oxidation to diacetyl and guanidine colour development are correctly separated. The readout is not direct butanediol quantification.

### Exact pinned METPO and CMM binding

grounding: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

All eight declared METPO mappings retain exact labels and entity roles. All four CMM relationships point to the actual nested mechanisms at their pinned revision; Nd retains its explicit missing METPO mapping.

### Full current assay graph inventory

completeness: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

All nine native records and all 24 graph edges remain covered by the initial edge-by-edge review plus verified unchanged content and scoped source re-review. Six concept and three operational identities remain intact; exclusions: none.

### Graph integrity and static projection

schema: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

The native schema requires edge evidence and conditions; semantic checks reject disconnected/dangling/cyclic structures and reverse inference from readouts. Static rendering preserves scopes, conditions and citations.

### PDF locators cover attached protocol caveats

evidence: supported. Targets: AssayMech:oxidase-test, AssayMech:methyl-red-test, AssayMech:voges-proskauer-test.

Oxidase theory and protocol cautions are now separately located and cited on the colour-generation edge; the shared MR/VP range now includes the page 6 incubation caution. Direct source inspection supports the correction.

## Findings

### F1: Protocol caveats extend beyond the cited PDF page ranges

minor / resolved / confirmed; issue key: assay-causal-protocol-locator-coverage.

The oxidase projection includes method-dependent response windows in a pp.1-2 locator, although methods occupy pp.3-5 and autooxidation caveats pp.6-7. The shared MR/VP locator ends at p.5, while the VP-specific incubation caution is on p.6. Core chemistry is supported; this is a bounded locator/provenance error.

Disposition: Independently inspected the corrected records and source projections at 60229c96156a6355c5c004c0f30354f5a90157c7. Oxidase pp. 3–5 contain method reading windows and pp. 6–7 contain autooxidation/context cautions, all covered by the new pp. 3–7 locator and second colour_generation evidence item. The MR/VP pp. 2–6 locator now includes the page 6 short/long incubation false-negative warning for VP. All affected targets are assessed; catalogue hashes and append-only histories verify. The original scientific graph claims and scopes are unchanged. All acceptance conditions of A1 are met through source reinspection, native/source checks and this exact predecessor linkage.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test. The assays have distinct identities and endpoints; shared MR/VP source and common instrumentation do not justify merging records. All existing records are in scope.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| asm-catalase | https://asm.org/getContentAsset/f641969c-db2b-4cf3-8c7d-6ada429a9f79/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Catalase-Test-Protocol.pdf?language=en-US; pdf:pages=1-3; Theory and slide/tube methods | supports | Peroxide decomposition to oxygen and the visible gas response; blood carryover and transfer-tool caveats inspected. |
| asm-oxidase | https://asm.org/ASM/media/protocol-images/Oxidase-Test-Protocol.pdf?ext=.pdf; pdf:pages=1-7; Theory, Figure 1, Protocols, Comments and Tips | supports | Cytochrome c mediates the TMPD response. Mechanism is on pp.1-2, reading protocols on pp.3-5 and autooxidation cautions on pp.6-7. Re-read the relevant protocol/comment pages for this resolution review. |
| asm-indole | https://asm.org/getContentAsset/e2c55ea1-d5c0-43e1-bfaf-66d2715c1e21/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Indole-Test-Protocol.pdf?language=en-US; pdf:pages=1-3; Theory and tube protocol | supports | Tryptophan degradation generates indole; acidic DMAB develops the red reagent-layer signal in the Kovacs tube variant. |
| asm-urease | https://asm.org/getattachment/ac4fe214-106d-407c-b6c6-e3bb49ac6ffb/urease-test-protocol-3223.pdf; pdf:pages=1-4; Theory and Christensen agar protocol, accessed as Tavily text extraction | supports | Ammonia-mediated alkalinization drives phenol red response. Medium buffering and the choice of Christensen agar versus Stuart broth condition sensitivity. |
| asm-mrvp | https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/methyl-red-and-voges-proskauer-test-protocols.pdf; pdf:pages=2-6; Theory and interpretation | supports | MR reflects acidification. VP detects acetoin through diacetyl/guanidine colour development; the VP-specific incubation caveat is on p.6. Re-read the relevant protocol/comment pages for this resolution review. |
| sklute2023 | https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1272245/full; html:#s2 and #s3; culture methods, ferrozine extraction, ferrihydrite results | supports | Matched abiotic controls and oxalate extraction define the Fe(II) measurement. Ferrihydrite interpretation cannot be generalized to poorly extracted products of other minerals. |
| marecos2025 | https://www.nature.com/articles/s42003-025-08061-4; html:#Sec16; Direct REE-bioleaching measurements | supports | Mon2 contact, post-contact filtration, nitric-acid dilution and ICP-MS with REE calibration and Rh standard establish the measured filtered-leachate fraction. |
| dodge2005 | https://pmc.ncbi.nlm.nih.gov/articles/PMC546758/; html:#sec7 and #sec15; microscopy preparation and intracellular localization | supports | Washed sections and TEM-selected EDS regions support local elemental detection; beam overlap, possible granule loss and electron-dense controls restrict inference. |
| metpo | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; Exact record-declared JSON Pointers in the pinned original source | supports | Original source bytes match the catalogue SHA-256; exact referenced labels, entity roles or nested mechanism IDs were inspected. |
| cmm-neodymium | https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/neodymium.yaml; Exact record-declared JSON Pointers in the pinned original source | supports | Original source bytes match the catalogue SHA-256; exact referenced labels, entity roles or nested mechanism IDs were inspected. |
| cmm-iron | https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/iron.yaml; Exact record-declared JSON Pointers in the pinned original source | supports | Original source bytes match the catalogue SHA-256; exact referenced labels, entity roles or nested mechanism IDs were inspected. |
| cmm-ferrihydrite | https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/ferrihydrite.yaml; Exact record-declared JSON Pointers in the pinned original source | supports | Original source bytes match the catalogue SHA-256; exact referenced labels, entity roles or nested mechanism IDs were inspected. |
| cmm-bismuth | https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/bismuth.yaml; Exact record-declared JSON Pointers in the pinned original source | supports | Original source bytes match the catalogue SHA-256; exact referenced labels, entity roles or nested mechanism IDs were inspected. |
| inventory | data/assays; all native YAML records | supports | Re-enumerated all nine maintained records, with 24 graph edges; none is excluded. All earlier scientific assessments are retained after exact comparisons and scoped re-review. |
| validation | just check; .temp/causal-graphs-20261210/check-remediation.log | supports | Post-remediation just check completed with exit 0: 305 passed, 3 skipped. The skips are empty skill-frontmatter parameter sets at test lines 190, 195 and 201; native lint, validation, history and source audit passed. Author-executed completed output was independently inspected; these checks do not establish scientific support. |
| governance | just check-vendored; .temp/causal-graphs-20261210/check-vendored-remediation.log | supports | Post-remediation just check-vendored completed with exit 0: all 22 governed artifacts match the immutable pin. Author-executed completed output was independently inspected; these checks do not establish scientific support. |
| representation | src/assaymech/schema/assaymech.yaml; AssayCausalGraph, AssayCausalNode, AssayCausalEdge; validate_causal_graph; record.html | supports | Reviewed closed nested evidence shapes, endpoint closure, uniqueness, acyclicity, terminal readouts, corpus coverage and escaped static edge rendering. No additional implementation defect was confirmed. |
| site | just check-site; .temp/causal-graphs-20261210/check-site-remediation.log | supports | Post-remediation just build-site and just check-site completed with exit 0: 9 records, 10 pages, all local links/fragments and bound hashes valid. Author-executed completed output was independently inspected; these checks do not establish scientific support. |
| prior-review | reviews/structured/20261210T084012Z-independent-assay-causal-graphs/review.yaml; All assessments; finding F1 | supports | The committed initial review independently inspected all nine graphs and 24 edges, all exact ontology/CMM bindings, and native implementation. It records the sole minor finding F1. Its committed bytes are unchanged. |
| correction | https://github.com/CultureBotAI/AssayMech/commit/60229c96156a6355c5c004c0f30354f5a90157c7; data/assays/{oxidase-test,methyl-red-test,voges-proskauer-test}.yaml; curation/sources/{asm-oxidase,asm-mrvp}.json; curation/source-catalogue.json; three 2026-12-10T0842 correction history sidecars | supports | The oxidase projection now separates theory pp. 1–2 from protocols/comments pp. 3–7, and colour_generation includes explicit reading-window/autooxidation evidence. All MR/VP record references and the shared projection use pp. 2–6. Projection SHA-256 values match the catalogue. All three new histories are append-only; original events remain intact. |
| unchanged-content | https://github.com/CultureBotAI/AssayMech/commit/60229c96156a6355c5c004c0f30354f5a90157c7; Entire data/assays cohort and native implementation; retained source snapshots | supports | Compared all nine records with 84b2fad48a0bb1d42e6f24fa50feb5a4e62bf2fb. The six unaffected records are identical. The three affected graphs have identical scope, nodes, limitations and non-evidence edge content. All 13 primary/database snapshots match the initial review hashes. Native schema, validator, audit, tests and template remain unchanged. |
| targeted-validation | just validate audit-seed; uv run --locked pytest -q tests/test_causal_graphs.py tests/test_seed_evidence.py | supports | Independent re-review validation and seed audit exited 0: 9 records, 4 CMM links, 21 METPO role rows and 14 sources. Focused causal graph and source-evidence tests passed: 45 passed in 12.27 seconds. |
| implementation-report | reviews/adversarial/20261210-assay-causal-implementation.md | supports | Independent implementation report is retained unchanged. It distinguishes the reviewer’s own broad checks from author-provided fresh-process mutation outputs that were inspected separately. No implementation file changed during locator remediation. |

## Limits And Additional Notes

- The graphs explain conditional assay signal generation; they are not complete protocols, organism outcome assertions, statistical causal models or performance validations.
- Urease was inspected through retained Tavily PDF text extraction because the legacy direct PDF URL failed; the extraction hash is transparently distinguished from original PDF bytes.
- Primary source bodies remain private due to rights; committed source projections are paraphrases, not independently sufficient substitutes for reading the source.
- The scope is graph support and related identity/measurement boundaries, not independent reanalysis of all numerical results or supplementary datasets in the source studies.
- The review does not assert successful Drive publication or authorize merge; library publication and CI are separate operational checks.
- Unchanged scientific content is assessed through the earlier full independent review plus exact record/source comparisons. This successor independently reran scoped validation and graph/evidence tests; final broad gates were executed by the author and their completed outputs were inspected and explicitly attributed. No clinical performance or quantitative causal model is certified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T084811Z-independent-assay-causal-rereview
kind: batch
repository: CultureBotAI/AssayMech
title: Independent full-cohort re-review after assay protocol locator corrections
started_at: '2026-12-10T08:43:57Z'
finished_at: '2026-12-10T08:48:11Z'
reviewer:
  identity: Codex independent causal-graph reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: A separately spawned reviewer inspected sources and ran checks;
    this reviewer did not author or edit the scientific records, schema, validator,
    source projections or site code.
skill: .claude/skills/curate-assay/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: At immutable revision 60229c96156a6355c5c004c0f30354f5a90157c7, all nine
  assay graphs and their 24 edges retain scientific support within their stated measurement
  limits. The three corrected records and two source projections were rechecked against
  ASM protocol pages; F1 is resolved with explicit predecessor lineage. Six other
  records are unchanged, and the three corrected graphs retain their original topology,
  mechanisms, conditions and scope. No open finding or new scientific or implementation
  defect was confirmed.
source:
  git_revision: 60229c96156a6355c5c004c0f30354f5a90157c7
  state: git_commit
  inputs:
  - path: curation/metpo-role-inventory.json
    sha256: 46bf56fcaf4000dc0a80e2d896c9c533e8f6e7ca0a9e9e26768e295e8bc852ef
    role: context
  - path: curation/seed-selection.json
    sha256: 9e84911d5e9147824cb81d4c7db14b0b3444c64e356cde459e056ac0735247c8
    role: context
  - path: curation/source-catalogue.json
    sha256: 40f170d7cd290289689f3a2c267c18b02a5b6ab84c66c1b48f7409dd9e47caef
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
    sha256: 53dd75f4e296752e63092d25b52e131059460079a77c7f8c2b154e343c982fad
    role: context
  - path: curation/sources/sklute2023.json
    sha256: f1ce356d0bb89d87a9f22c941c5f4c59bc73b06f7ed7c4dd16ad303992d6c18e
    role: context
  - path: data/assays/ax17-extracted-feii-ferrozine.yaml
    sha256: 417b98dc614ecb8d3371c4814d72afa2fb8d1a85c3f1282029d0535dc5c71c95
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
  - path: docs/causal-graphs.md
    sha256: 618a04401ae24c619c10abbcefeecb886a2afd66ab1d2c2e08f720d241cc1bc6
    role: context
  - path: history/records/ax17-extracted-feii-ferrozine/2026-11-09T023832Z-assay-stream-c-381808.yaml
    sha256: f47fb4098249f2cc45365c17b8bd229ba1acedc44a800887a555cd0e66374f1f
    role: context
  - path: history/records/ax17-extracted-feii-ferrozine/2026-12-10T083246Z-codex-assay-causal-d01bad.yaml
    sha256: d16d12c3ad55bf6886efc38237ba67f325e7e4d5151954b165f78b12913a9130
    role: context
  - path: history/records/catalase-test/2026-11-09T023832Z-assay-stream-c-8407c5.yaml
    sha256: 2838a979217fafbc21d5506ab41dd2f28da22e73f0b1dfc9d451e6ec93b337f3
    role: context
  - path: history/records/catalase-test/2026-12-10T083257Z-codex-assay-causal-5317f4.yaml
    sha256: a9f5628675c8361210d3e6005c224d0c13985848d3b01d6d6259dc38e0704595
    role: context
  - path: history/records/fusarium-intracellular-bi-tem-eds/2026-11-09T023832Z-assay-stream-c-a2281d.yaml
    sha256: e72f2ad4f0c0e4bab7f12f6ac9366c66ceaa5b32e2075a60717aafff9e235ef7
    role: context
  - path: history/records/fusarium-intracellular-bi-tem-eds/2026-12-10T083310Z-codex-assay-causal-bfa442.yaml
    sha256: 5e03059ec20838f66314febb87ed734448dd1b1780d2526ac45e34c71c1ff43b
    role: context
  - path: history/records/indole-test/2026-11-09T023832Z-assay-stream-c-529036.yaml
    sha256: 555788c1c3714157ae1109b92d55a20f18c613f98cd2e7cc5fa5618d1ab7cbfd
    role: context
  - path: history/records/indole-test/2026-12-10T083322Z-codex-assay-causal-60452e.yaml
    sha256: df44075fdb8030af5942bb1e47b960e0db59d509b0ef7430edbac2dba1bb31e8
    role: context
  - path: history/records/methyl-red-test/2026-11-09T023832Z-assay-stream-c-2cb5df.yaml
    sha256: 17bfdddcca03b83ff35e531eec76ba35a2bc7298fe44624c7c251939c95f4b78
    role: context
  - path: history/records/methyl-red-test/2026-12-10T083334Z-codex-assay-causal-4e03c7.yaml
    sha256: 1edbd177a641e56557200a0c82bb232aa647a14c5b440e53b1758dde1f176792
    role: context
  - path: history/records/methyl-red-test/2026-12-10T084219Z-codex-assay-causal-663b8f.yaml
    sha256: 0213a09ec05cf47cd6a67b0a83bb2aece70528d4c5934ecc9b63a657ffc3ea51
    role: context
  - path: history/records/nd-bioleaching-icp-ms/2026-11-09T023832Z-assay-stream-c-26f319.yaml
    sha256: 3ab8053f5d2bca891446d7c2d589f1b3f537734ffd4dfd313d8e781c8fc118c5
    role: context
  - path: history/records/nd-bioleaching-icp-ms/2026-12-10T083346Z-codex-assay-causal-b5b4f8.yaml
    sha256: d6b9df28bbb60e3db57dc5a0b889439a1b47d5de0e1dec912a9fcbdaddf640c5
    role: context
  - path: history/records/oxidase-test/2026-11-09T023832Z-assay-stream-c-3faaa7.yaml
    sha256: 3f38cc824c63345f411b45291e8696f9f383f5c4d95ad13366c54ba1d6f7bcce
    role: context
  - path: history/records/oxidase-test/2026-12-10T083401Z-codex-assay-causal-c507b6.yaml
    sha256: 387a6232e8180007b6ae86196dd79e88cb1df1731bcfae3228c6d14cd1cfaa21
    role: context
  - path: history/records/oxidase-test/2026-12-10T084231Z-codex-assay-causal-cf74e5.yaml
    sha256: e48506cdc4c85edd10a4596696c5fa000afdffdad58af335c1c7e33b9e7f768f
    role: context
  - path: history/records/urease-test/2026-11-09T023832Z-assay-stream-c-0fe536.yaml
    sha256: 8721d5bd861351964ed3f812f1935ceb92703a6c8c7502e8e03bb97532a13d4e
    role: context
  - path: history/records/urease-test/2026-12-10T083417Z-codex-assay-causal-7aa166.yaml
    sha256: 71f6c5e1eba8af71fb992c6b8b92217e297e2b9c2eeeab4c40eec842241537f4
    role: context
  - path: history/records/voges-proskauer-test/2026-11-09T023833Z-assay-stream-c-3f6983.yaml
    sha256: e03fbd4c84a9c9d2274fde2d362b7ef3a1502cc05cee4d66255783ff5b3712df
    role: context
  - path: history/records/voges-proskauer-test/2026-12-10T083436Z-codex-assay-causal-62be5a.yaml
    sha256: 94ee21f993b756cd73dbe6312154d2dcf816e107fd3e5ec6535d47c642e04559
    role: context
  - path: history/records/voges-proskauer-test/2026-12-10T084244Z-codex-assay-causal-ad0cb1.yaml
    sha256: 62dc0bf88a4712663771a55e0d303af7a39ca657a9791d4a1d2a959e42c7036d
    role: context
  - path: reviews/adversarial/20261210-assay-causal-implementation.md
    sha256: 365d89e0d51f77cd642c3fcb945927bd61bc5c4d012c5e7f71fca4882518d082
    role: context
  - path: reviews/structured/20261210T084012Z-independent-assay-causal-graphs/review.yaml
    sha256: 6f30cffa70b5c8bfd383d8925daf769b550d7214dd30055c0647a0099b5739af
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 5568a816660b6e278619bda7a854add8742ce0d2abde0064a1e712903ebf279c
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: 9afc1a88cb6f0703c06f29e9f80ef895e37b5051b9c1f5578af1a74b47dd92f0
    role: context
  - path: src/assaymech/site.py
    sha256: 2f9fbf05ab9ee0e1d42deaca6550408e9f8cf4a504a834315154c896ed585edd
    role: context
  - path: src/assaymech/site_templates/record.html
    sha256: a5f5377675718a37a8257c801dfc10fcb44150a35e67664f8e0a1eeffd4f9be8
    role: context
  - path: src/assaymech/validate.py
    sha256: ced37a8093a53700618502404d6303463d1f788e536d45f3b02c547a923b1f3b
    role: context
  - path: tests/test_causal_graphs.py
    sha256: e8e183ea099c4fbcfb209247b24cb02ecb8433ff78e9c8f2e424917a2b3531b7
    role: context
  - path: tests/test_seed_evidence.py
    sha256: 46b6bf306fdd342b8aea54431f57a083fe393f33ee3a7290b768b4ae06099a74
    role: context
  - path: tests/test_site.py
    sha256: 7e82c88d56f4d64c047a67bbbeb9ea889e393927f5f0b76126c359a1d589ae78
    role: context
scope:
  description: All nine native assay records and all 24 causal edges at the reviewed
    immutable revision. The initial full edge-by-edge scientific and implementation
    review is retained for unchanged content; this successor explicitly verifies all
    record differences, all retained source snapshot hashes, and the three affected
    records against the corrected primary-source coverage.
  selection: Complete data/assays/*.yaml inventory including ignored/hidden-file enumeration;
    no maintained record excluded.
  coverage: full
  population_size: 9
  reviewed_target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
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
    role: native record maintained through just new-history
- target_id: AssayMech:catalase-test
  path: data/assays/catalase-test.yaml
  label: catalase test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/catalase-test.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:fusarium-intracellular-bi-tem-eds
  path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
  label: TEM-EDS localization assay for intracellular Bi in Fusarium sp. BI
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/fusarium-intracellular-bi-tem-eds.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:indole-test
  path: data/assays/indole-test.yaml
  label: indole test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/indole-test.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:methyl-red-test
  path: data/assays/methyl-red-test.yaml
  label: methyl red test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/methyl-red-test.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:nd-bioleaching-icp-ms
  path: data/assays/nd-bioleaching-icp-ms.yaml
  label: ICP-MS assay of Nd in synthetic-phosphate bioleachate
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/nd-bioleaching-icp-ms.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:oxidase-test
  path: data/assays/oxidase-test.yaml
  label: oxidase test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/oxidase-test.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:urease-test
  path: data/assays/urease-test.yaml
  label: urease test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/urease-test.yaml
    role: native record maintained through just new-history
- target_id: AssayMech:voges-proskauer-test
  path: data/assays/voges-proskauer-test.yaml
  label: Voges-Proskauer test
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/voges-proskauer-test.yaml
    role: native record maintained through just new-history
checks:
- check_id: native
  name: Native lint, schema, records, history, sources and tests
  status: passed
  required: true
  summary: 'Post-remediation just check completed with exit 0: 305 passed, 3 skipped.
    The skips are empty skill-frontmatter parameter sets at test lines 190, 195 and
    201; native lint, validation, history and source audit passed.'
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  command: just check
  exit_code: 0
  evidence_ids:
  - validation
  scope_note: Executed by the author after remediation; completed output independently
    inspected by this reviewer.
- check_id: vendored
  name: Governed payload integrity
  status: passed
  required: true
  summary: 'Post-remediation just check-vendored completed with exit 0: all 22 governed
    artifacts match the immutable pin.'
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  command: just check-vendored
  exit_code: 0
  evidence_ids:
  - governance
  scope_note: Executed by the author after remediation; completed output independently
    inspected by this reviewer.
- check_id: site
  name: Built static graph projection
  status: passed
  required: true
  summary: 'Post-remediation just build-site and just check-site completed with exit
    0: 9 records, 10 pages, all local links/fragments and bound hashes valid.'
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  command: just check-site
  exit_code: 0
  evidence_ids:
  - site
  scope_note: Executed by the author after remediation; completed output independently
    inspected by this reviewer.
- check_id: pinned-bindings
  name: Original immutable METPO/CMM identities
  status: passed
  required: true
  summary: Exact identities were independently inspected in the initial review; all
    five pinned original source hashes and all corresponding record bindings remain
    unchanged.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - metpo
  - cmm-neodymium
  - cmm-iron
  - cmm-ferrihydrite
  - cmm-bismuth
  - prior-review
  - unchanged-content
- check_id: independent-targeted
  name: Independent correction validation and graph/source tests
  status: passed
  required: true
  summary: Native validation/source audit passed; 45 focused tests passed.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  command: just validate audit-seed; uv run --locked pytest -q tests/test_causal_graphs.py
    tests/test_seed_evidence.py
  exit_code: 0
  evidence_ids:
  - targeted-validation
evidence:
- evidence_id: asm-catalase
  kind: primary_source
  reference: https://asm.org/getContentAsset/f641969c-db2b-4cf3-8c7d-6ada429a9f79/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Catalase-Test-Protocol.pdf?language=en-US
  locator: pdf:pages=1-3; Theory and slide/tube methods
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Peroxide decomposition to oxygen and the visible gas response; blood carryover
    and transfer-tool caveats inspected.
  snapshot_sha256: 04ba7b44253b064c1c8eac9a796940af4aafe01a464f6036dfb409a2e76e1951
- evidence_id: asm-oxidase
  kind: primary_source
  reference: https://asm.org/ASM/media/protocol-images/Oxidase-Test-Protocol.pdf?ext=.pdf
  locator: pdf:pages=1-7; Theory, Figure 1, Protocols, Comments and Tips
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: Cytochrome c mediates the TMPD response. Mechanism is on pp.1-2, reading
    protocols on pp.3-5 and autooxidation cautions on pp.6-7. Re-read the relevant
    protocol/comment pages for this resolution review.
  snapshot_sha256: 046e88e69e99713c370e98beddd0fedce2e89a4c44de8f1241879e7e42ddd96f
- evidence_id: asm-indole
  kind: primary_source
  reference: https://asm.org/getContentAsset/e2c55ea1-d5c0-43e1-bfaf-66d2715c1e21/dfc3d011-8f63-43f6-9ed8-4b444333a1d0/Indole-Test-Protocol.pdf?language=en-US
  locator: pdf:pages=1-3; Theory and tube protocol
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Tryptophan degradation generates indole; acidic DMAB develops the red reagent-layer
    signal in the Kovacs tube variant.
  snapshot_sha256: 277abec5a5552fcbb8bb35c6382eb5bd043ee89614f92da116e925876722b56b
- evidence_id: asm-urease
  kind: primary_source
  reference: https://asm.org/getattachment/ac4fe214-106d-407c-b6c6-e3bb49ac6ffb/urease-test-protocol-3223.pdf
  locator: pdf:pages=1-4; Theory and Christensen agar protocol, accessed as Tavily
    text extraction
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Ammonia-mediated alkalinization drives phenol red response. Medium buffering
    and the choice of Christensen agar versus Stuart broth condition sensitivity.
  snapshot_sha256: 4d7f5a12f79afa74bb08f23381c267781778b37d3c54b0dce083e9b04c339565
- evidence_id: asm-mrvp
  kind: primary_source
  reference: https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/methyl-red-and-voges-proskauer-test-protocols.pdf
  locator: pdf:pages=2-6; Theory and interpretation
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: MR reflects acidification. VP detects acetoin through diacetyl/guanidine
    colour development; the VP-specific incubation caveat is on p.6. Re-read the relevant
    protocol/comment pages for this resolution review.
  snapshot_sha256: da2cdb7fcabc748c944d3851382972ed028f86e8860b5e477eb2d39c243077b0
- evidence_id: sklute2023
  kind: primary_source
  reference: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2023.1272245/full
  locator: 'html:#s2 and #s3; culture methods, ferrozine extraction, ferrihydrite
    results'
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Matched abiotic controls and oxalate extraction define the Fe(II) measurement.
    Ferrihydrite interpretation cannot be generalized to poorly extracted products
    of other minerals.
  snapshot_sha256: ae6a5be1b49ab7b40cff0a901e7d66262d4944a3bb35a94761323c5b0d07b039
- evidence_id: marecos2025
  kind: primary_source
  reference: https://www.nature.com/articles/s42003-025-08061-4
  locator: html:#Sec16; Direct REE-bioleaching measurements
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Mon2 contact, post-contact filtration, nitric-acid dilution and ICP-MS
    with REE calibration and Rh standard establish the measured filtered-leachate
    fraction.
  snapshot_sha256: 4156dc4a3e2691c29a2003a2a17c812c2bc7e762e44841333d0615babec61eb3
- evidence_id: dodge2005
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC546758/
  locator: 'html:#sec7 and #sec15; microscopy preparation and intracellular localization'
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Washed sections and TEM-selected EDS regions support local elemental detection;
    beam overlap, possible granule loss and electron-dense controls restrict inference.
  snapshot_sha256: 21681a548f63bb9a7953504c27dfd351d455368724c1e58a07033268908eb8b3
- evidence_id: metpo
  kind: database
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: Exact record-declared JSON Pointers in the pinned original source
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Original source bytes match the catalogue SHA-256; exact referenced labels,
    entity roles or nested mechanism IDs were inspected.
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: cmm-neodymium
  kind: database
  reference: https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/neodymium.yaml
  locator: Exact record-declared JSON Pointers in the pinned original source
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Original source bytes match the catalogue SHA-256; exact referenced labels,
    entity roles or nested mechanism IDs were inspected.
  snapshot_sha256: 91a74a542eb1dbd45aeb4cbd24f3ced3f382854dc7e7e3d2292effcded89341f
- evidence_id: cmm-iron
  kind: database
  reference: https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/iron.yaml
  locator: Exact record-declared JSON Pointers in the pinned original source
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Original source bytes match the catalogue SHA-256; exact referenced labels,
    entity roles or nested mechanism IDs were inspected.
  snapshot_sha256: 92f6792df8c1b65d3377d91b9cf7817b42a4558cb0618e4db8f2f97382aad62d
- evidence_id: cmm-ferrihydrite
  kind: database
  reference: https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/ferrihydrite.yaml
  locator: Exact record-declared JSON Pointers in the pinned original source
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Original source bytes match the catalogue SHA-256; exact referenced labels,
    entity roles or nested mechanism IDs were inspected.
  snapshot_sha256: 4ef266f47c11833c25999d545382bdc9831259541c720884bd07330f05ee1de3
- evidence_id: cmm-bismuth
  kind: database
  reference: https://github.com/CultureBotAI/CMMMech/blob/df061de720fb9884dcc6e41369a3049cef52a059/data/records/bismuth.yaml
  locator: Exact record-declared JSON Pointers in the pinned original source
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Original source bytes match the catalogue SHA-256; exact referenced labels,
    entity roles or nested mechanism IDs were inspected.
  snapshot_sha256: 1df7276c9545a4cc13a9a289e3aca1bb68da4794f59034c04a625cb1f86984ea
- evidence_id: inventory
  kind: search
  reference: data/assays
  locator: all native YAML records
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: Re-enumerated all nine maintained records, with 24 graph edges; none is
    excluded. All earlier scientific assessments are retained after exact comparisons
    and scoped re-review.
  search_scope: rg --no-ignore --hidden --files data/assays included ignored and hidden
    files; the only additional file was .gitkeep. No maintained assay candidate was
    excluded.
- evidence_id: validation
  kind: validation
  reference: just check
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: 'Post-remediation just check completed with exit 0: 305 passed, 3 skipped.
    The skips are empty skill-frontmatter parameter sets at test lines 190, 195 and
    201; native lint, validation, history and source audit passed. Author-executed
    completed output was independently inspected; these checks do not establish scientific
    support.'
  snapshot_sha256: 34f808b74e20f9407d434869d1af09c26b1c9aa40cd239ba635590e2050e5294
  locator: .temp/causal-graphs-20261210/check-remediation.log
- evidence_id: governance
  kind: validation
  reference: just check-vendored
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: 'Post-remediation just check-vendored completed with exit 0: all 22 governed
    artifacts match the immutable pin. Author-executed completed output was independently
    inspected; these checks do not establish scientific support.'
  snapshot_sha256: b1f169d103aaefa930745468bcca171e5867b9cc49e4e74311e458097e3252a6
  locator: .temp/causal-graphs-20261210/check-vendored-remediation.log
- evidence_id: representation
  kind: record_content
  reference: src/assaymech/schema/assaymech.yaml
  locator: AssayCausalGraph, AssayCausalNode, AssayCausalEdge; validate_causal_graph;
    record.html
  accessed_at: '2026-12-10T08:40:12Z'
  support: supports
  summary: Reviewed closed nested evidence shapes, endpoint closure, uniqueness, acyclicity,
    terminal readouts, corpus coverage and escaped static edge rendering. No additional
    implementation defect was confirmed.
- evidence_id: site
  kind: validation
  reference: just check-site
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: 'Post-remediation just build-site and just check-site completed with exit
    0: 9 records, 10 pages, all local links/fragments and bound hashes valid. Author-executed
    completed output was independently inspected; these checks do not establish scientific
    support.'
  snapshot_sha256: e1dc785dfccea17be90c5fd42a5df232915310d95bf338b4db24181d6102def3
  locator: .temp/causal-graphs-20261210/check-site-remediation.log
- evidence_id: prior-review
  kind: prior_review
  reference: reviews/structured/20261210T084012Z-independent-assay-causal-graphs/review.yaml
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: The committed initial review independently inspected all nine graphs and
    24 edges, all exact ontology/CMM bindings, and native implementation. It records
    the sole minor finding F1. Its committed bytes are unchanged.
  locator: All assessments; finding F1
  snapshot_sha256: 6f30cffa70b5c8bfd383d8925daf769b550d7214dd30055c0647a0099b5739af
- evidence_id: correction
  kind: record_content
  reference: https://github.com/CultureBotAI/AssayMech/commit/60229c96156a6355c5c004c0f30354f5a90157c7
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: The oxidase projection now separates theory pp. 1–2 from protocols/comments
    pp. 3–7, and colour_generation includes explicit reading-window/autooxidation
    evidence. All MR/VP record references and the shared projection use pp. 2–6. Projection
    SHA-256 values match the catalogue. All three new histories are append-only; original
    events remain intact.
  locator: data/assays/{oxidase-test,methyl-red-test,voges-proskauer-test}.yaml; curation/sources/{asm-oxidase,asm-mrvp}.json;
    curation/source-catalogue.json; three 2026-12-10T0842 correction history sidecars
- evidence_id: unchanged-content
  kind: record_content
  reference: https://github.com/CultureBotAI/AssayMech/commit/60229c96156a6355c5c004c0f30354f5a90157c7
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: Compared all nine records with 84b2fad48a0bb1d42e6f24fa50feb5a4e62bf2fb.
    The six unaffected records are identical. The three affected graphs have identical
    scope, nodes, limitations and non-evidence edge content. All 13 primary/database
    snapshots match the initial review hashes. Native schema, validator, audit, tests
    and template remain unchanged.
  locator: Entire data/assays cohort and native implementation; retained source snapshots
- evidence_id: targeted-validation
  kind: validation
  reference: just validate audit-seed; uv run --locked pytest -q tests/test_causal_graphs.py
    tests/test_seed_evidence.py
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: 'Independent re-review validation and seed audit exited 0: 9 records, 4
    CMM links, 21 METPO role rows and 14 sources. Focused causal graph and source-evidence
    tests passed: 45 passed in 12.27 seconds.'
- evidence_id: implementation-report
  kind: prior_review
  reference: reviews/adversarial/20261210-assay-causal-implementation.md
  accessed_at: '2026-12-10T08:48:11Z'
  support: supports
  summary: Independent implementation report is retained unchanged. It distinguishes
    the reviewer’s own broad checks from author-provided fresh-process mutation outputs
    that were inspected separately. No implementation file changed during locator
    remediation.
  snapshot_sha256: 365d89e0d51f77cd642c3fcb945927bd61bc5c4d012c5e7f71fca4882518d082
assessments:
- assessment_id: graph-ax17-extracted-feii-ferrozine
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: The graph preserves Ax17/ferrihydrite scope, extraction-defined Fe(II),
    filtration timing and background controls. It does not infer mineral phase from
    the readout.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  evidence_ids:
  - sklute2023
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - sklute2023
- assessment_id: graph-catalase-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: Catalase-mediated peroxide decomposition produces oxygen, which gives the
    bubble readout. False positives and protocol dependence remain explicit.
  target_ids:
  - AssayMech:catalase-test
  evidence_ids:
  - asm-catalase
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-catalase
- assessment_id: graph-fusarium-intracellular-bi-tem-eds
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: The graph conservatively begins with preparation of Bi-containing sections
    and ends with elemental detection in a TEM-selected region. It does not invent
    transport, Bi chemical speciation or unique polyphosphate binding.
  target_ids:
  - AssayMech:fusarium-intracellular-bi-tem-eds
  evidence_ids:
  - dodge2005
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - dodge2005
- assessment_id: graph-indole-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: Tryptophanase-dependent indole production and acidic DMAB colour development
    are separated and specifically scoped to the Kovacs tube variant.
  target_ids:
  - AssayMech:indole-test
  evidence_ids:
  - asm-indole
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-indole
- assessment_id: graph-methyl-red-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: Acid production, buffered-medium acidification and methyl-red response
    are distinct steps. The graph does not assert that MR and VP outcomes must be
    inverse.
  target_ids:
  - AssayMech:methyl-red-test
  evidence_ids:
  - asm-mrvp
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-mrvp
- assessment_id: graph-nd-bioleaching-icp-ms
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: The graph follows Mon2-derived leachate into the filtered and acid-diluted
    ICP-MS aliquot. It does not assign an unmeasured acid/ligand mechanism or call
    the endpoint intracellular uptake or percent recovery.
  target_ids:
  - AssayMech:nd-bioleaching-icp-ms
  evidence_ids:
  - marecos2025
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - marecos2025
- assessment_id: graph-oxidase-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: The graph correctly routes electron transfer through cytochrome c before
    oxidation of TMPD. It does not equate the colour response with a quantitative
    respiration rate.
  target_ids:
  - AssayMech:oxidase-test
  evidence_ids:
  - asm-oxidase
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-oxidase
- assessment_id: graph-urease-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: Hydrolysis, ammonia generation, pH increase and phenol-red response form
    the supported conditional chain. Buffer dependence and concept status are retained.
  target_ids:
  - AssayMech:urease-test
  evidence_ids:
  - asm-urease
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-urease
- assessment_id: graph-voges-proskauer-test
  area: graph
  topic: Conditional assay signal-generation mechanism
  outcome: supported
  summary: Acetoin production, reagent-dependent oxidation to diacetyl and guanidine
    colour development are correctly separated. The readout is not direct butanediol
    quantification.
  target_ids:
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - asm-mrvp
  - prior-review
  - unchanged-content
  dimensions:
  - name: evidence-scope
    value: ONTOLOGY_ASSAY_CONCEPT
    definition: Preserved assay concept versus sourced operational method boundary.
    evidence_ids:
    - asm-mrvp
- assessment_id: grounding
  area: grounding
  topic: Exact pinned METPO and CMM binding
  outcome: supported
  summary: All eight declared METPO mappings retain exact labels and entity roles.
    All four CMM relationships point to the actual nested mechanisms at their pinned
    revision; Nd retains its explicit missing METPO mapping.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - metpo
  - cmm-neodymium
  - cmm-iron
  - cmm-ferrihydrite
  - cmm-bismuth
  - prior-review
  - unchanged-content
- assessment_id: coverage
  area: completeness
  topic: Full current assay graph inventory
  outcome: supported
  summary: 'All nine native records and all 24 graph edges remain covered by the initial
    edge-by-edge review plus verified unchanged content and scoped source re-review.
    Six concept and three operational identities remain intact; exclusions: none.'
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - inventory
  - prior-review
  - unchanged-content
  metrics:
  - name: Reviewed causal edges
    value: 24
    unit: edges
    definition: Unique edge objects reviewed across the nine graphs.
    denominator: 24
- assessment_id: implementation
  area: schema
  topic: Graph integrity and static projection
  outcome: supported
  summary: The native schema requires edge evidence and conditions; semantic checks
    reject disconnected/dangling/cyclic structures and reverse inference from readouts.
    Static rendering preserves scopes, conditions and citations.
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - representation
  - validation
  - governance
  - prior-review
  - unchanged-content
  - implementation-report
  - targeted-validation
- assessment_id: locator-coverage
  area: evidence
  topic: PDF locators cover attached protocol caveats
  outcome: supported
  summary: Oxidase theory and protocol cautions are now separately located and cited
    on the colour-generation edge; the shared MR/VP range now includes the page 6
    incubation caution. Direct source inspection supports the correction.
  target_ids:
  - AssayMech:oxidase-test
  - AssayMech:methyl-red-test
  - AssayMech:voges-proskauer-test
  evidence_ids:
  - asm-oxidase
  - asm-mrvp
  - prior-review
  - unchanged-content
  - correction
  - targeted-validation
findings:
- finding_id: F1
  issue_key: assay-causal-protocol-locator-coverage
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Protocol caveats extend beyond the cited PDF page ranges
  description: The oxidase projection includes method-dependent response windows in
    a pp.1-2 locator, although methods occupy pp.3-5 and autooxidation caveats pp.6-7.
    The shared MR/VP locator ends at p.5, while the VP-specific incubation caution
    is on p.6. Core chemistry is supported; this is a bounded locator/provenance error.
  target_ids:
  - AssayMech:oxidase-test
  - AssayMech:methyl-red-test
  - AssayMech:voges-proskauer-test
  field_paths:
  - causal_graph.edges[*].conditions
  - causal_graph.limitations
  - evidence[*].locator
  - curation/sources/asm-oxidase.json#/locators
  - curation/sources/asm-mrvp.json#/locators
  evidence_ids:
  - asm-oxidase
  - asm-mrvp
  - prior-review
  - correction
  - unchanged-content
  - targeted-validation
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/oxidase-test.yaml
    role: native maintained source
  - repository: CultureBotAI/AssayMech
    path: data/assays/methyl-red-test.yaml
    role: native maintained source
  - repository: CultureBotAI/AssayMech
    path: data/assays/voges-proskauer-test.yaml
    role: native maintained source
  - repository: CultureBotAI/AssayMech
    path: curation/sources/asm-oxidase.json
    role: native maintained source
  - repository: CultureBotAI/AssayMech
    path: curation/sources/asm-mrvp.json
    role: native maintained source
  - repository: CultureBotAI/AssayMech
    path: curation/source-catalogue.json
    role: native maintained source
  external_issues:
  - https://github.com/CultureBotAI/AssayMech/issues/13
  previous_occurrences:
  - repository: CultureBotAI/AssayMech
    review_id: 20261210T084012Z-independent-assay-causal-graphs
    finding_id: F1
  disposition_reason: Independently inspected the corrected records and source projections
    at 60229c96156a6355c5c004c0f30354f5a90157c7. Oxidase pp. 3–5 contain method reading
    windows and pp. 6–7 contain autooxidation/context cautions, all covered by the
    new pp. 3–7 locator and second colour_generation evidence item. The MR/VP pp.
    2–6 locator now includes the page 6 short/long incubation false-negative warning
    for VP. All affected targets are assessed; catalogue hashes and append-only histories
    verify. The original scientific graph claims and scopes are unchanged. All acceptance
    conditions of A1 are met through source reinspection, native/source checks and
    this exact predecessor linkage.
actions: []
boundary_decisions:
- action: retain
  target_ids:
  - AssayMech:ax17-extracted-feii-ferrozine
  - AssayMech:catalase-test
  - AssayMech:fusarium-intracellular-bi-tem-eds
  - AssayMech:indole-test
  - AssayMech:methyl-red-test
  - AssayMech:nd-bioleaching-icp-ms
  - AssayMech:oxidase-test
  - AssayMech:urease-test
  - AssayMech:voges-proskauer-test
  rationale: The assays have distinct identities and endpoints; shared MR/VP source
    and common instrumentation do not justify merging records. All existing records
    are in scope.
  evidence_ids:
  - inventory
  - asm-mrvp
  - sklute2023
  - marecos2025
  - dodge2005
limitations:
- The graphs explain conditional assay signal generation; they are not complete protocols,
  organism outcome assertions, statistical causal models or performance validations.
- Urease was inspected through retained Tavily PDF text extraction because the legacy
  direct PDF URL failed; the extraction hash is transparently distinguished from original
  PDF bytes.
- Primary source bodies remain private due to rights; committed source projections
  are paraphrases, not independently sufficient substitutes for reading the source.
- The scope is graph support and related identity/measurement boundaries, not independent
  reanalysis of all numerical results or supplementary datasets in the source studies.
- The review does not assert successful Drive publication or authorize merge; library
  publication and CI are separate operational checks.
- Unchanged scientific content is assessed through the earlier full independent review
  plus exact record/source comparisons. This successor independently reran scoped
  validation and graph/evidence tests; final broad gates were executed by the author
  and their completed outputs were inspected and explicitly attributed. No clinical
  performance or quantitative causal model is certified.
tags:
- causal-graphs
- microbiology
- independent-review
- rereview
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261210T084012Z-independent-assay-causal-graphs
  relationship: Successor full-cohort review resolving F1 after independently verified
    citation corrections.
```
