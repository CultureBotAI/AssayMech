# Independent scientific review of all ten assay causal graphs after main integration

- Review: 20261211T040032Z-independent-ten-assay-causal-review
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-11T03:51:00Z
- Finished UTC: 2026-12-11T04:00:32Z
- Reviewer: Codex independent causal-graph reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

At immutable revision 85d046a0be7f354019337ae7ef2123207526f920, all ten assay graphs, comprising 37 nodes and 27 edges, are supported within their stated measurement limits. The original nine record bytes are unchanged and their full scientific assessments are explicitly carried forward. The three new pigment graph edges were independently checked against the original article. M1 is resolved by the reviewed source-binding fix with exact historical lineage; the earlier F1 locator correction remains effective. No open finding remains.

## Scope And Provenance

All ten native assay records and all 27 causal edges at the reviewed immutable revision; full carry-forward of nine byte-identical records plus direct source review of the new pigment graph, ontology binding, merge integration and M1 correction.

Selection: Complete data/assays inventory, including ignored and hidden files; no current assay excluded.
Coverage: full; 10 reviewed / 10 in the declared population.
Source: git_commit at Git base 85d046a0be7f354019337ae7ef2123207526f920.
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
| Full native gate on an identical committed tree | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Strict PR CI completed just check: 353 passed, 3 skipped; native lint, data/history validation and source audit passed. |
| Independent source, graph and merge-provenance regressions | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | 93 tests passed; exact tested input hashes match the reviewed commit. |
| Governed payload integrity | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | All 22 governed artifacts match the immutable pin. |
| Committed static catalogue projection | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Ten records, eleven pages, valid local links/fragments and bound hashes. |
| Inert candidate template/profile validation | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Current managed template and valid candidate workflow profile. |
| Exact ontology and mechanism bindings | passed | True | AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test | Earlier METPO/CMM binding assessments remain valid for unchanged records; produces was independently inspected in original pinned METPO bytes. |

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

grounding: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

Nine declared METPO mappings retain exact labels and entity roles, including the newly verified produces object property. Four CMM mechanism relationships remain unchanged; Nd and pigment gaps remain explicit.

### Full current assay graph inventory

completeness: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

All ten native records and 27 edges are covered: unchanged nine-record scientific assessments plus direct source review of all three pigment edges. Six concepts and four operational methods retain their identities; exclusions: none.

### Graph integrity and static projection

schema: supported. Targets: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test.

Native graph integrity and rendering are preserved. The merge retains both locator formats, and M1 is resolved by per-study allowlisting and graph-only secondary-use accounting on operational edges.

### PDF locators cover attached protocol caveats

evidence: supported. Targets: AssayMech:oxidase-test, AssayMech:methyl-red-test, AssayMech:voges-proskauer-test.

Oxidase theory and protocol cautions are now separately located and cited on the colour-generation edge; the shared MR/VP range now includes the page 6 incubation caution. Direct source inspection supports the correction.

### Pigment graph edge: extraction_yields_pigment_solution

graph: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

Wash, tissue grinding in excess 7:2 acetone/methanol, ten-minute ice incubation and 16000g centrifugation produce the pigment-containing supernatant. The graph limits this to solvent-recoverable pigments and asserts no complete extraction.

### Pigment graph edge: chromatography_separates_pigments

graph: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

C18 reversed-phase separation, column temperature, flow and 14-minute gradient followed by 23-minute hold are explicit. The 15.5- and 18.7-minute pigment species substantiate distinct retention times.

### Pigment graph edge: eluting_pigments_generate_absorbance

graph: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

Diode-array detection and 440/665/770nm absorbance monitoring produce peaks and spectra; fig5 explicitly states retention-time and spectrum comparison with standards.

### Pigment identity, ontology and measurement limits

scope: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The graph ends at chromatographic optical signals. It does not infer numerical yield conversion, complete extraction, biosynthetic flux or photosynthetic function. Retention time and standards supplement identical BChl absorbance spectra. Existing record and reported-quantity limitations are preserved.

## Findings

### F1: Protocol caveats extend beyond the cited PDF page ranges

minor / resolved / confirmed; issue key: assay-causal-protocol-locator-coverage.

The oxidase projection includes method-dependent response windows in a pp.1-2 locator, although methods occupy pp.3-5 and autooxidation caveats pp.6-7. The shared MR/VP locator ends at p.5, while the VP-specific incubation caution is on p.6. Core chemistry is supported; this is a bounded locator/provenance error.

Disposition: The earlier F1 locator correction remains effective: all affected record bytes and their ASM source projections are unchanged from the passing nine-record review. The source-page coverage defect has not returned.

### M1: Operational graph evidence bypasses the declared-study allowlist

minor / resolved / confirmed; issue key: operational-graph-study-binding.

The merged source audit accepts an unrelated but retained study on an operational causal edge. Existing curated edges are not alleged unsupported; the defect is the missing per-assay study-binding guard and graph-only secondary-source use accounting.

Disposition: At 85d046a0be7f354019337ae7ef2123207526f920, every operational graph edge is checked against the declared study allowlist and graph-only secondary use is counted. Independent replay rejects the original Ax17/Nd substitution and accepts the declared-secondary fixture. Ninety-three relevant tests passed, and the inspected fresh-process author mutation causes both new regressions to fail without the fix. All issue 40 acceptance conditions are met.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:ax17-extracted-feii-ferrozine, AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay, AssayMech:catalase-test, AssayMech:fusarium-intracellular-bi-tem-eds, AssayMech:indole-test, AssayMech:methyl-red-test, AssayMech:nd-bioleaching-icp-ms, AssayMech:oxidase-test, AssayMech:urease-test, AssayMech:voges-proskauer-test. Distinct assay identities and measurement endpoints remain separate. The pigment protocol is one scoped operational assay across its tested pigments; it does not create organism-level phenotype records.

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
| inventory | data/assays; all native YAML records | supports | Ten maintained assay records contain 37 nodes and 27 edges; all are reviewed with no exclusions. |
| validation | https://github.com/CultureBotAI/AssayMech/actions/runs/48709347849; Strict CI: just check on synthetic merge 7ed9fba; identical Git tree to reviewed head | supports | Inspected completed CI log: 353 tests passed, 3 skipped; native lint, ten-record validation, source and history checks passed. Synthetic merge tree equality to the reviewed head was independently verified. |
| governance | just check-vendored; .temp/causal-graphs-20261210/check-vendored-remediation.log | supports | Author-run completed check-vendored and strict CI both verified all 22 governed artifacts against the immutable pin. |
| representation | src/assaymech/schema/assaymech.yaml; AssayCausalGraph, AssayCausalNode, AssayCausalEdge; validate_causal_graph; record.html | supports | Reviewed closed nested evidence shapes, endpoint closure, uniqueness, acyclicity, terminal readouts, corpus coverage and escaped static edge rendering. No additional implementation defect was confirmed. The native graph schema and rendering remain unchanged after the main merge; the source-binding integration is assessed separately. |
| site | just check-site; .temp/causal-graphs-20261210/check-site-remediation.log | supports | Author-run committed rebuild and check passed: ten records, eleven pages, valid local links/fragments and bound hashes. Earlier uncommitted-source refusal was a sequencing guard, not a code defect. |
| prior-review | reviews/structured/20261210T084811Z-independent-assay-causal-rereview/review.yaml; All assessments; finding F1 | supports | Earlier independent full review of nine graphs and 24 edges, including F1 resolution. All nine record byte hashes still match. |
| correction | https://github.com/CultureBotAI/AssayMech/commit/60229c96156a6355c5c004c0f30354f5a90157c7; data/assays/{oxidase-test,methyl-red-test,voges-proskauer-test}.yaml; curation/sources/{asm-oxidase,asm-mrvp}.json; curation/source-catalogue.json; three 2026-12-10T0842 correction history sidecars | supports | The oxidase projection now separates theory pp. 1–2 from protocols/comments pp. 3–7, and colour_generation includes explicit reading-window/autooxidation evidence. All MR/VP record references and the shared projection use pp. 2–6. Projection SHA-256 values match the catalogue. All three new histories are append-only; original events remain intact. |
| unchanged-content | https://github.com/CultureBotAI/AssayMech/commit/85d046a0be7f354019337ae7ef2123207526f920; Entire data/assays cohort and native implementation; retained source snapshots | supports | All nine earlier records are byte-identical to the passing review. The pigment record differs from the merged main version only by its new graph and one appended history event. Native graph schema and validator are unchanged; source-audit integration is separately reviewed. |
| targeted-validation | uv run --locked pytest -q tests/test_seed_evidence.py tests/test_causal_graphs.py tests/test_pigment_review_provenance.py | supports | Independent post-fix suite passed 93 tests in 46.49 seconds. Input hashes were checked against the exact reviewed commit. Independent probes also verified rejection of undeclared operational edge evidence and acceptance of declared graph-only secondary use. |
| implementation-report | reviews/adversarial/20261210-assay-causal-implementation.md | supports | Independent implementation report is retained unchanged. It distinguishes the reviewer’s own broad checks from author-provided fresh-process mutation outputs that were inspected separately. No implementation file changed during locator remediation. |
| pigment-article | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#sec4.1, xml:#sec4.2, xml:#sec4.3, xml:#sec2.1, xml:#sec2.2, xml:#sec2.3, xml:#fig2, xml:#fig3, xml:#fig5 | supports | Independently verified DOI/PMCID and CC BY 4.0 in the exact original XML; read methods 4.1–4.3, results 2.1–2.3 and figure captions 2/3/5. Extraction, separation, optical detection and their stated limits match the graph. |
| metpo-produces | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1522 | supports | The original pinned node has IRI METPO:2000202, label produces, type PROPERTY and propertyType OBJECT. TESTS_PREDICATE preserves its role; it is not an assay identity or organism result. |
| pigment-prior-review | reviews/structured/20261211T010709Z-pigment-hplc-record/review.yaml | supports | The independently reviewed main-branch pigment record and its four prior history events remain unchanged apart from adding the new graph and one history event. Prior plotted-trace and quantitative-field assessment is retained. |
| M1-history | reviews/structured/20261211T035646Z-operational-graph-study-binding-initial/review.yaml; finding M1; stable key operational-graph-study-binding | supports | The historical governed review preserves M1 at merge1764dec and its confirmed unrelated-source acceptance failure; issue 40 records acceptance conditions. |
| M1-fix | https://github.com/CultureBotAI/AssayMech/commit/85d046a0be7f354019337ae7ef2123207526f920; src/assaymech/seed_audit.py operational edge loop; tests/test_seed_evidence.py two new edge-binding tests | supports | The five-line operational-edge loop now enforces declared-study membership and includes graph-only secondary references in used-source accounting. Independent replays meet both acceptance cases; the two regressions pass. |
| M1-mutation | .temp/causal-graphs-20261211-main-sync/mutation-no-edge-binding.log | supports | Author-provided fresh-process private-package mutation was inspected: removing only the edge guard/accounting yields the two expected regression failures. Reviewer did not execute this mutation; production source hash remains unchanged. |
| merge-integration | https://github.com/CultureBotAI/AssayMech/commit/1764dec000038d1ece008bff83568c85c64158ec | supports | Verified the two-parent merge, exact union of 15 source entries, main strict XML/HTML/worksheet checks, retained branch PDF locator branch and all previous scientific record bytes. |
| template-validation | just check-template | supports | Author-run completed template check reports current managed content, runtime_activation false and a valid candidate workflow profile. |
| ci-tree | https://api.github.com/repos/CultureBotAI/AssayMech/commits/7ed9fba7df5c6cddb45601817c7a1d501af7f764 | supports | GitHub commit API confirmed the CI synthetic merge parents and tree. Tree 87432c1b11872da94eaa1f1475b7cddf1b8dfb74 equals the reviewed head tree. |
| integration-supplement | reviews/adversarial/20261211-assay-causal-main-sync.md | supports | Independent public implementation supplement preserves M1 before/after evidence, code review, exact revisions, test attribution and limitations. |

## Limits And Additional Notes

- The graphs explain conditional assay signal generation; they are not complete protocols, organism outcome assertions, statistical causal models or performance validations.
- Nine records are explicitly carried forward through byte-identical content and prior full scientific review; their primary sources were not all re-read during this integration review.
- The new pigment source inspection read original main-article text and figure captions. Prior main-branch review inspected plotted traces; supplementary tables and independent numerical reanalysis are outside this graph review.
- Pigment calibration from signal to molecules per cell, injection volume, biological replicate count and dispersion statistic remain unspecified in the main article; no quantitative conversion edge is asserted.
- Urease remains based on the retained Tavily PDF text extraction because the legacy direct PDF URL failed; its extraction hash is distinguished from original PDF bytes.
- Source existence and passing structural gates do not establish scientific entailment. The broad gate is attributed CI evidence on a verified identical tree; the independent local test scope comprises 93 relevant tests.
- This review does not assert new Drive publication, authorize PR merge or activate a runtime.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T040032Z-independent-ten-assay-causal-review
kind: batch
repository: CultureBotAI/AssayMech
title: Independent scientific review of all ten assay causal graphs after main integration
started_at: '2026-12-11T03:51:00Z'
finished_at: '2026-12-11T04:00:32Z'
reviewer:
  identity: Codex independent causal-graph reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: A separately tasked reviewer did not author or edit the scientific
    records, merge, source-audit fix, regression tests or site code. The reviewer
    inspected original evidence, replayed the defect, independently ran focused checks
    and assessed the exact fixed revision.
skill: .claude/skills/curate-assay/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: At immutable revision 85d046a0be7f354019337ae7ef2123207526f920, all ten assay
  graphs, comprising 37 nodes and 27 edges, are supported within their stated measurement
  limits. The original nine record bytes are unchanged and their full scientific assessments
  are explicitly carried forward. The three new pigment graph edges were independently
  checked against the original article. M1 is resolved by the reviewed source-binding
  fix with exact historical lineage; the earlier F1 locator correction remains effective.
  No open finding remains.
source:
  git_revision: 85d046a0be7f354019337ae7ef2123207526f920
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
  - path: docs/causal-graphs.md
    sha256: a65a2b4127d135b24b55d22262dbce8b1563f63f845425a4a894dee65554e31a
    role: context
  - path: docs/record-review-profile.md
    sha256: be834e43f9daf332093c830a7b61c2f2237ca32dc8b6118e7a8105af154baf61
    role: context
  - path: docs/seed-provenance.md
    sha256: ab552c513312add7427c6751e87805b3808ed7b9f182d6f26bd7149e3c9cc81b
    role: context
  - path: history/records/ax17-extracted-feii-ferrozine/2026-11-09T023832Z-assay-stream-c-381808.yaml
    sha256: f47fb4098249f2cc45365c17b8bd229ba1acedc44a800887a555cd0e66374f1f
    role: context
  - path: history/records/ax17-extracted-feii-ferrozine/2026-12-10T083246Z-codex-assay-causal-d01bad.yaml
    sha256: d16d12c3ad55bf6886efc38237ba67f325e7e4d5151954b165f78b12913a9130
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T133334Z-assay-microbio-curation-265ae0.yaml
    sha256: 9047565a39d2a443299d8c4fbedd207bc06530e3321537864449dfe46a330067
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T141030Z-assay-microbio-curation-7705df.yaml
    sha256: 27f28897e18cacbb34b1de7f0a33c450ba3fec851292c0571386d2f700c25aea
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T222257Z-codex-pr15-review-27947a.yaml
    sha256: 88322a917833aebb61ec136f8fdcaf1aa16ee8a1d49e67e81e10d40e3378e7d8
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-11T010318Z-codex-pigment-review-b211ea.yaml
    sha256: 77c7997caeca93036d2c195badb40e16750ed6f35b83f00e97e29b16ff12b71b
    role: context
  - path: history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-11T035411Z-codex-assay-causal-graphs-45b331.yaml
    sha256: ed419a2df266f44463b3ff339d17d32d96d7d6b9c7bc7685c86b43cb36310ef7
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
  - path: reviews/structured/20261210T084811Z-independent-assay-causal-rereview/review.yaml
    sha256: 7345d95b0dff9f0a30338479b6f2d7770b3e9beb06ac1748df5f58d307fb13fd
    role: context
  - path: reviews/structured/20261211T010709Z-pigment-hplc-record/review.yaml
    sha256: 60b3594cd38f4f4c7f083777838a692c2f59d38f2f52c67449ae125eb55c5ec4
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 5568a816660b6e278619bda7a854add8742ce0d2abde0064a1e712903ebf279c
    role: context
  - path: src/assaymech/seed_audit.py
    sha256: 2345578a2cbf59af180ea3530217b4214109f86a0b1275dffb183565ea8e7383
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
  - path: tests/test_pigment_review_provenance.py
    sha256: f9241d0d43d13982e0d25d6bd5dd95eba3e96b13747beeb786c4865120ab5b2c
    role: context
  - path: tests/test_seed_evidence.py
    sha256: dccc99dba087c0c7f375671e4f6e328af480447449eb7c2357cff822b54f7cb8
    role: context
  - path: tests/test_site.py
    sha256: 7e82c88d56f4d64c047a67bbbeb9ea889e393927f5f0b76126c359a1d589ae78
    role: context
scope:
  description: All ten native assay records and all 27 causal edges at the reviewed
    immutable revision; full carry-forward of nine byte-identical records plus direct
    source review of the new pigment graph, ontology binding, merge integration and
    M1 correction.
  selection: Complete data/assays inventory, including ignored and hidden files; no
    current assay excluded.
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
checks:
- check_id: native-ci
  name: Full native gate on an identical committed tree
  status: passed
  required: true
  summary: 'Strict PR CI completed just check: 353 passed, 3 skipped; native lint,
    data/history validation and source audit passed.'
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
  command: just check
  exit_code: 0
  evidence_ids:
  - validation
  - ci-tree
  scope_note: GitHub Actions executed synthetic merge 7ed9fba; independently verified
    tree equality to reviewed head85d046a. This is attributed CI evidence, not an
    independent local full-suite run.
- check_id: independent-targeted
  name: Independent source, graph and merge-provenance regressions
  status: passed
  required: true
  summary: 93 tests passed; exact tested input hashes match the reviewed commit.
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
  command: uv run --locked pytest -q tests/test_seed_evidence.py tests/test_causal_graphs.py
    tests/test_pigment_review_provenance.py
  exit_code: 0
  evidence_ids:
  - targeted-validation
- check_id: vendored
  name: Governed payload integrity
  status: passed
  required: true
  summary: All 22 governed artifacts match the immutable pin.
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
  command: just check-vendored
  exit_code: 0
  evidence_ids:
  - governance
  scope_note: Author-run completed output and strict CI output independently inspected.
- check_id: site
  name: Committed static catalogue projection
  status: passed
  required: true
  summary: Ten records, eleven pages, valid local links/fragments and bound hashes.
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
  command: just build-site; just check-site
  exit_code: 0
  evidence_ids:
  - site
  scope_note: Author-run committed rerun independently inspected; initial pre-commit
    sequencing refusal is explicitly distinguished.
- check_id: template
  name: Inert candidate template/profile validation
  status: passed
  required: true
  summary: Current managed template and valid candidate workflow profile.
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
  command: just check-template
  exit_code: 0
  evidence_ids:
  - template-validation
  scope_note: Author-run completed output independently inspected; no runtime activation
    is claimed.
- check_id: pinned-bindings
  name: Exact ontology and mechanism bindings
  status: passed
  required: true
  summary: Earlier METPO/CMM binding assessments remain valid for unchanged records;
    produces was independently inspected in original pinned METPO bytes.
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
  - metpo
  - metpo-produces
  - cmm-neodymium
  - cmm-iron
  - cmm-ferrihydrite
  - cmm-bismuth
  - prior-review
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
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Ten maintained assay records contain 37 nodes and 27 edges; all are reviewed
    with no exclusions.
  search_scope: rg --no-ignore --hidden --files data/assays included ignored and hidden
    files. Ten YAML records plus .gitkeep were found.
- evidence_id: validation
  kind: validation
  reference: https://github.com/CultureBotAI/AssayMech/actions/runs/48709347849
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: 'Inspected completed CI log: 353 tests passed, 3 skipped; native lint,
    ten-record validation, source and history checks passed. Synthetic merge tree
    equality to the reviewed head was independently verified.'
  snapshot_sha256: 5217c9966f92df29c681b4a415b2fdd757e35d5bfb5c0ecf2d93de3de7487fcb
  locator: 'Strict CI: just check on synthetic merge 7ed9fba; identical Git tree to
    reviewed head'
- evidence_id: governance
  kind: validation
  reference: just check-vendored
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Author-run completed check-vendored and strict CI both verified all 22
    governed artifacts against the immutable pin.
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
    implementation defect was confirmed. The native graph schema and rendering remain
    unchanged after the main merge; the source-binding integration is assessed separately.
- evidence_id: site
  kind: validation
  reference: just check-site
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: 'Author-run committed rebuild and check passed: ten records, eleven pages,
    valid local links/fragments and bound hashes. Earlier uncommitted-source refusal
    was a sequencing guard, not a code defect.'
  snapshot_sha256: 0c5684f39f1f8b779a0b9ddb3eb26dfddcdf4409bb15e82a7340033de7ba8412
  locator: .temp/causal-graphs-20261210/check-site-remediation.log
- evidence_id: prior-review
  kind: prior_review
  reference: reviews/structured/20261210T084811Z-independent-assay-causal-rereview/review.yaml
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Earlier independent full review of nine graphs and 24 edges, including
    F1 resolution. All nine record byte hashes still match.
  locator: All assessments; finding F1
  snapshot_sha256: 7345d95b0dff9f0a30338479b6f2d7770b3e9beb06ac1748df5f58d307fb13fd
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
  reference: https://github.com/CultureBotAI/AssayMech/commit/85d046a0be7f354019337ae7ef2123207526f920
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: All nine earlier records are byte-identical to the passing review. The
    pigment record differs from the merged main version only by its new graph and
    one appended history event. Native graph schema and validator are unchanged; source-audit
    integration is separately reviewed.
  locator: Entire data/assays cohort and native implementation; retained source snapshots
- evidence_id: targeted-validation
  kind: validation
  reference: uv run --locked pytest -q tests/test_seed_evidence.py tests/test_causal_graphs.py
    tests/test_pigment_review_provenance.py
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Independent post-fix suite passed 93 tests in 46.49 seconds. Input hashes
    were checked against the exact reviewed commit. Independent probes also verified
    rejection of undeclared operational edge evidence and acceptance of declared graph-only
    secondary use.
  snapshot_sha256: aed7eb4d37239859b0226b2ff120376bfea67decdee88dee2663d7355e658052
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
- evidence_id: pigment-article
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Independently verified DOI/PMCID and CC BY 4.0 in the exact original XML;
    read methods 4.1–4.3, results 2.1–2.3 and figure captions 2/3/5. Extraction, separation,
    optical detection and their stated limits match the graph.
  locator: JATS xml:#sec4.1, xml:#sec4.2, xml:#sec4.3, xml:#sec2.1, xml:#sec2.2, xml:#sec2.3,
    xml:#fig2, xml:#fig3, xml:#fig5
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: metpo-produces
  kind: database
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: The original pinned node has IRI METPO:2000202, label produces, type PROPERTY
    and propertyType OBJECT. TESTS_PREDICATE preserves its role; it is not an assay
    identity or organism result.
  locator: /graphs/0/nodes/1522
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: pigment-prior-review
  kind: prior_review
  reference: reviews/structured/20261211T010709Z-pigment-hplc-record/review.yaml
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: The independently reviewed main-branch pigment record and its four prior
    history events remain unchanged apart from adding the new graph and one history
    event. Prior plotted-trace and quantitative-field assessment is retained.
  snapshot_sha256: 60b3594cd38f4f4c7f083777838a692c2f59d38f2f52c67449ae125eb55c5ec4
- evidence_id: M1-history
  kind: prior_review
  reference: reviews/structured/20261211T035646Z-operational-graph-study-binding-initial/review.yaml
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: The historical governed review preserves M1 at merge1764dec and its confirmed
    unrelated-source acceptance failure; issue 40 records acceptance conditions.
  locator: finding M1; stable key operational-graph-study-binding
  snapshot_sha256: 06b83c58f747182648f8db6304eadfec12e23501b3e50e8e40a219b5cd2bdaa7
- evidence_id: M1-fix
  kind: record_content
  reference: https://github.com/CultureBotAI/AssayMech/commit/85d046a0be7f354019337ae7ef2123207526f920
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: The five-line operational-edge loop now enforces declared-study membership
    and includes graph-only secondary references in used-source accounting. Independent
    replays meet both acceptance cases; the two regressions pass.
  locator: src/assaymech/seed_audit.py operational edge loop; tests/test_seed_evidence.py
    two new edge-binding tests
- evidence_id: M1-mutation
  kind: validation
  reference: .temp/causal-graphs-20261211-main-sync/mutation-no-edge-binding.log
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: 'Author-provided fresh-process private-package mutation was inspected:
    removing only the edge guard/accounting yields the two expected regression failures.
    Reviewer did not execute this mutation; production source hash remains unchanged.'
  snapshot_sha256: e4be0b871de66f9aaa1f21675a3c07621d5ee489df59e281cf9793eb74196938
- evidence_id: merge-integration
  kind: record_content
  reference: https://github.com/CultureBotAI/AssayMech/commit/1764dec000038d1ece008bff83568c85c64158ec
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Verified the two-parent merge, exact union of 15 source entries, main strict
    XML/HTML/worksheet checks, retained branch PDF locator branch and all previous
    scientific record bytes.
- evidence_id: template-validation
  kind: validation
  reference: just check-template
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Author-run completed template check reports current managed content, runtime_activation
    false and a valid candidate workflow profile.
  snapshot_sha256: 030e0eb537ed201122f757ff08dd76518dd507fd0d533ace868188fbeeb72c7f
- evidence_id: ci-tree
  kind: authority
  reference: https://api.github.com/repos/CultureBotAI/AssayMech/commits/7ed9fba7df5c6cddb45601817c7a1d501af7f764
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: GitHub commit API confirmed the CI synthetic merge parents and tree. Tree
    87432c1b11872da94eaa1f1475b7cddf1b8dfb74 equals the reviewed head tree.
  snapshot_sha256: 62148e18c65c89f875103c345bc2ef1908e7706e6c052f8ca7b4c67a3083541e
- evidence_id: integration-supplement
  kind: record_content
  reference: reviews/adversarial/20261211-assay-causal-main-sync.md
  accessed_at: '2026-12-11T04:00:32Z'
  support: supports
  summary: Independent public implementation supplement preserves M1 before/after
    evidence, code review, exact revisions, test attribution and limitations.
  snapshot_sha256: ece13ec8ce5d5a823163558e0a02204ee1bc8e4c443e3749d4de5a9bcc6b00b9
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
  summary: Nine declared METPO mappings retain exact labels and entity roles, including
    the newly verified produces object property. Four CMM mechanism relationships
    remain unchanged; Nd and pigment gaps remain explicit.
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
  - metpo
  - cmm-neodymium
  - cmm-iron
  - cmm-ferrihydrite
  - cmm-bismuth
  - prior-review
  - unchanged-content
  - metpo-produces
- assessment_id: coverage
  area: completeness
  topic: Full current assay graph inventory
  outcome: supported
  summary: 'All ten native records and 27 edges are covered: unchanged nine-record
    scientific assessments plus direct source review of all three pigment edges. Six
    concepts and four operational methods retain their identities; exclusions: none.'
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
  - inventory
  - prior-review
  - unchanged-content
  - pigment-article
  metrics:
  - name: Reviewed causal edges
    value: 27
    unit: edges
    definition: Unique edge objects reviewed across the nine graphs.
    denominator: 27
- assessment_id: implementation
  area: schema
  topic: Graph integrity and static projection
  outcome: supported
  summary: Native graph integrity and rendering are preserved. The merge retains both
    locator formats, and M1 is resolved by per-study allowlisting and graph-only secondary-use
    accounting on operational edges.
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
  - representation
  - validation
  - governance
  - prior-review
  - unchanged-content
  - implementation-report
  - targeted-validation
  - merge-integration
  - M1-history
  - M1-fix
  - M1-mutation
  - integration-supplement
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
- assessment_id: pigment-extraction_yields_pigment_solution
  area: graph
  topic: 'Pigment graph edge: extraction_yields_pigment_solution'
  outcome: supported
  summary: Wash, tissue grinding in excess 7:2 acetone/methanol, ten-minute ice incubation
    and 16000g centrifugation produce the pigment-containing supernatant. The graph
    limits this to solvent-recoverable pigments and asserts no complete extraction.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - pigment-article
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Conditional signal-generation chain in the reported engineered E.
      coli C43(DE3) assay.
    evidence_ids:
    - pigment-article
- assessment_id: pigment-chromatography_separates_pigments
  area: graph
  topic: 'Pigment graph edge: chromatography_separates_pigments'
  outcome: supported
  summary: C18 reversed-phase separation, column temperature, flow and 14-minute gradient
    followed by 23-minute hold are explicit. The 15.5- and 18.7-minute pigment species
    substantiate distinct retention times.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - pigment-article
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Conditional signal-generation chain in the reported engineered E.
      coli C43(DE3) assay.
    evidence_ids:
    - pigment-article
- assessment_id: pigment-eluting_pigments_generate_absorbance
  area: graph
  topic: 'Pigment graph edge: eluting_pigments_generate_absorbance'
  outcome: supported
  summary: Diode-array detection and 440/665/770nm absorbance monitoring produce peaks
    and spectra; fig5 explicitly states retention-time and spectrum comparison with
    standards.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - pigment-article
  dimensions:
  - name: evidence-scope
    value: OPERATIONAL_ASSAY
    definition: Conditional signal-generation chain in the reported engineered E.
      coli C43(DE3) assay.
    evidence_ids:
    - pigment-article
- assessment_id: pigment-boundaries
  area: scope
  topic: Pigment identity, ontology and measurement limits
  outcome: supported
  summary: The graph ends at chromatographic optical signals. It does not infer numerical
    yield conversion, complete extraction, biosynthetic flux or photosynthetic function.
    Retention time and standards supplement identical BChl absorbance spectra. Existing
    record and reported-quantity limitations are preserved.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - pigment-article
  - metpo-produces
  - pigment-prior-review
  - unchanged-content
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
    review_id: 20261210T084811Z-independent-assay-causal-rereview
    finding_id: F1
  disposition_reason: 'The earlier F1 locator correction remains effective: all affected
    record bytes and their ASM source projections are unchanged from the passing nine-record
    review. The source-page coverage defect has not returned.'
- finding_id: M1
  issue_key: operational-graph-study-binding
  category: evidence
  severity: minor
  status: resolved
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
  - M1-history
  - M1-fix
  - targeted-validation
  - M1-mutation
  - integration-supplement
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: src/assaymech/seed_audit.py
    role: maintained source-binding implementation and regressions
  - repository: CultureBotAI/AssayMech
    path: tests/test_seed_evidence.py
    role: maintained source-binding implementation and regressions
  external_issues:
  - https://github.com/CultureBotAI/AssayMech/issues/40
  previous_occurrences:
  - repository: CultureBotAI/AssayMech
    review_id: 20261211T035646Z-operational-graph-study-binding-initial
    finding_id: M1
  disposition_reason: At 85d046a0be7f354019337ae7ef2123207526f920, every operational
    graph edge is checked against the declared study allowlist and graph-only secondary
    use is counted. Independent replay rejects the original Ax17/Nd substitution and
    accepts the declared-secondary fixture. Ninety-three relevant tests passed, and
    the inspected fresh-process author mutation causes both new regressions to fail
    without the fix. All issue 40 acceptance conditions are met.
actions: []
boundary_decisions:
- action: retain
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
  rationale: Distinct assay identities and measurement endpoints remain separate.
    The pigment protocol is one scoped operational assay across its tested pigments;
    it does not create organism-level phenotype records.
  evidence_ids:
  - inventory
  - prior-review
  - pigment-article
  - pigment-prior-review
limitations:
- The graphs explain conditional assay signal generation; they are not complete protocols,
  organism outcome assertions, statistical causal models or performance validations.
- Nine records are explicitly carried forward through byte-identical content and prior
  full scientific review; their primary sources were not all re-read during this integration
  review.
- The new pigment source inspection read original main-article text and figure captions.
  Prior main-branch review inspected plotted traces; supplementary tables and independent
  numerical reanalysis are outside this graph review.
- Pigment calibration from signal to molecules per cell, injection volume, biological
  replicate count and dispersion statistic remain unspecified in the main article;
  no quantitative conversion edge is asserted.
- Urease remains based on the retained Tavily PDF text extraction because the legacy
  direct PDF URL failed; its extraction hash is distinguished from original PDF bytes.
- Source existence and passing structural gates do not establish scientific entailment.
  The broad gate is attributed CI evidence on a verified identical tree; the independent
  local test scope comprises 93 relevant tests.
- This review does not assert new Drive publication, authorize PR merge or activate
  a runtime.
tags:
- causal-graphs
- microbiology
- independent-review
- main-integration
- rereview
related_reviews:
- repository: CultureBotAI/AssayMech
  review_id: 20261210T084811Z-independent-assay-causal-rereview
  relationship: Carries forward unchanged nine-record scientific assessments and reaffirms
    the resolved F1 locator finding.
- repository: CultureBotAI/AssayMech
  review_id: 20261211T010709Z-pigment-hplc-record
  relationship: Retains the pre-graph pigment record assessment; all prior pigment
    fields and history remain unchanged.
- repository: CultureBotAI/AssayMech
  review_id: 20261211T035646Z-operational-graph-study-binding-initial
  relationship: Resolves the historical M1 operational graph study-binding finding
    at the exact fixed revision.
links:
- https://github.com/CultureBotAI/AssayMech/issues/40
- https://github.com/CultureBotAI/AssayMech/pull/14
- https://github.com/CultureBotAI/AssayMech/actions/runs/48709347849
```
