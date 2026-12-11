# Scientific review of the Chen and Hunter photopigment HPLC assay

- Review: 20261211T010709Z-pigment-hplc-record
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-11T01:03:47Z
- Finished UTC: 2026-12-11T01:07:09Z
- Reviewer: Codex independent pigment assay reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The primary article supports chromatographic identification of the five named pigments and the reported per-cell amounts in the tested strains. The record distinguishes the reported quantities from their undocumented calculation, ties the empty-vector comparison to matching target peaks and limits the ontology claim to the produces property.

## Scope And Provenance

All claims and fields of one maintained assay, including its method, controls, results, limitations, history, source bindings and ontology grounding.

Selection: The owner selected the Chen and Hunter photopigment assay as the complete scientific population for this submission.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2c39f17bfcd940c15c6f10dfdc26b4ce2d6e734e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml | maintained | Extraction and HPLC-DAD measurement of bacterial photopigments |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native validation, audit and tests | passed | True | AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | The pre-save worktree passed native checks. Ten assay records validated and pytest reported 308 passed and three skipped. |
| Governed artifact synchronization | passed | True | AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | All 22 vendored artifacts matched the pinned revision. |
| Closed LinkML schemas | passed | True | AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | The repository validated its closed schemas. |
| Primary evidence and ontology verification | passed | True | AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | Read the original article sections, inspected the plotted reference and empty-vector traces, and checked the original ontology node against the maintained projections. |

## Scientific And Domain Assessments

### Record identity and endpoint

identity: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The identifier, filename and assay class describe the extraction and HPLC-DAD measurement. Pigment identification and the reported quantities are supported endpoints in the tested strain set.

### Chromatography and sample handling

evidence: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

Section 4.3 supports the recorded extraction order, ten-minute incubation on ice, 14-minute linear change and 23-minute hold. Sections 4.1–4.2 support the separately stated cultivation context.

### Standards and empty-vector controls

completeness: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The standard materials and matching spectra support the stated positive comparisons. Each of the three figure references supports the absence of matching target peaks in the relevant control, allowing for unrelated signal.

### Identification versus reported amounts

quantity: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The retention times, absorption spectra, example amounts and unit match the results. The record attributes amounts to the authors and preserves uncertainty about their calculation and the reported ± statistic.

### Exact produces predicate and evidence scope

grounding: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

METPO:2000202 is an object property. TESTS_PREDICATE places it in the correct role. Chromatographic observations supply the evidence for the tested pigments and amounts.

### Interpretation and transferability

scope: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The record limits the method to its demonstrated sample context, distinguishes cultivation from extract handling, and avoids assigning an organism-wide phenotype or CMM mechanism.

### Source bindings and record history

provenance: supported. Targets: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay.

The paper identity, CC BY 4.0 attribution, pinned METPO node, two source projections, selection binding and four history sidecars agree with the maintained record. The inspection manifest identifies the exact reviewed file bytes.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| article-method | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#sec4.1, xml:#sec4.2 and xml:#sec4.3 | supports | The paper identifies the host, cultivation medium and dark growth conditions. Section 4.3 places grinding before the ice incubation and distinguishes the changing solvent composition from the subsequent constant-composition hold. It identifies the detector, wavelengths and pigment reference materials. |
| article-results | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#sec2.1, xml:#sec2.2 and xml:#sec2.3 | supports | The results identify chlorophyll a, geranylgeranyl-bacteriochlorophyll a, bacteriochlorophyll a, neurosporene and beta-carotene in the stated experiments. They provide retention times, absorption spectra and selected amounts expressed in molecules per cell. |
| article-limitations | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#sec2.1–xml:#sec2.3 and xml:#sec4.2–xml:#sec4.3 | supports | The authors give amounts with ± values. The inspected main article leaves the peak-to-amount conversion, injection volume, biological replicate count and meaning of ± unspecified. It distinguishes dark cultivation from immediate analysis or storage of vacuum-dried extracts. |
| figure-chlorophyll | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#fig2, chromatograms and absorption spectra | supports | The empty-vector comparison lacks the chlorophyll a peak matching the extract reference. The sample peak has the expected retention and spectrum. |
| figure-bacteriochlorophyll | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#fig3, chromatograms and absorption spectra | supports | The reference and test traces identify the bacteriochlorophyll forms. The empty-vector control lacks corresponding target peaks. |
| figure-carotenoids | https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/; JATS xml:#fig5, panels A–C | supports | The plotted standards support assignments across the chlorophyll, bacteriochlorophyll and carotenoid traces. Empty-vector traces can contain other signal and lack peaks matching the target assignments. |
| metpo | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; /graphs/0/nodes/1522 | supports | The node IRI is https://w3id.org/metpo/2000202 with label produces, type PROPERTY and propertyType OBJECT. This verifies the ontology identity and the role chosen for a predicate test. |
| record | data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml; id, record_kind, method, measurement, controls, ontology_groundings, limitations, evidence and inline history | supports | The native record has a stable assay identifier, records pigment identification and reported amounts separately, and bounds interpretation to the source's host and tested materials. Four curation events have matching sidecars. |
| projection | curation/sources/chen-2023-pmc10443036.json; locators, six JATS sections and three figures | supports | All nine locators resolve in the hashed original article XML. The projection attributes phase timing to the methods and control comparisons to the corresponding figures. |
| binding | curation/seed-selection.json; seed binding for AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay | supports | The selection binds one primary article and carries no CMM mechanism target for this assay. |
| roles | curation/metpo-role-inventory.json; METPO:2000202, seed_ids | supports | The selected assay appears under the produces predicate. The ontology projection and source catalogue identify the same upstream node and immutable revision. |

## Limits And Additional Notes

- The main article leaves the calculation of molecules per cell, injection volume, biological replicate count and dispersion statistic unspecified. These gaps limit independent reproduction of the numerical yields.
- The control interpretation applies to the named target peaks in the published traces. It does not establish a general detection limit.
- The scientific assessment covers the main article and its displayed figures. The supplementary tables were outside the evidence used for this assessment.
- The input hashes identify a pre-commit working tree anchored to the main-branch revision recorded in source.git_revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T010709Z-pigment-hplc-record
kind: record
repository: CultureBotAI/AssayMech
title: Scientific review of the Chen and Hunter photopigment HPLC assay
started_at: '2026-12-11T01:03:47Z'
finished_at: '2026-12-11T01:07:09Z'
reviewer:
  identity: Codex independent pigment assay reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: Reviewed the final assay, its source projections and supporting
    figures independently of the curator who edited the record and appended its history.
skill: review-yaml-record
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The primary article supports chromatographic identification of the five named
  pigments and the reported per-cell amounts in the tested strains. The record distinguishes
  the reported quantities from their undocumented calculation, ties the empty-vector
  comparison to matching target peaks and limits the ontology claim to the produces
  property.
source:
  git_revision: 2c39f17bfcd940c15c6f10dfdc26b4ce2d6e734e
  state: working_tree
  inputs:
  - path: LICENSE-DATA
    sha256: 2b7099e819f71fe6b8ef0d47a8e4950c1b0cd72a0c1bd782c1eb5d1c3d779ebe
    role: context
  - path: curation/metpo-role-inventory.json
    sha256: 2afe339ede1088e2d51f6c0aa80929f9917dfbacc03dd0b6ee8120b0f8afe2c5
    role: context
  - path: curation/seed-selection.json
    sha256: df880116cb741b4a53fecf9c201e55a9e72c1cbaf7d4bcf25c8938e356231172
    role: context
  - path: curation/source-catalogue.json
    sha256: a30eb59ee8a8c91bf02274f48095bb899bce707c866ca53023432b6888dae080
    role: context
  - path: curation/sources/chen-2023-pmc10443036.json
    sha256: 3092af697d31f47b4a822d86877f9439da32ad498d075264d0eb9b3c84219b19
    role: context
  - path: curation/sources/metpo.json
    sha256: f93fff8fe0ae89f12d3fc37136883e866307e16d5e103221178bd14a4a4a0ab9
    role: context
  - path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    sha256: 7cff1581cd977e5f4dd509ee789178c4ae6519b7fbc01b396422a3b675ffb08c
    role: target
  - path: docs/record-review-profile.md
    sha256: be834e43f9daf332093c830a7b61c2f2237ca32dc8b6118e7a8105af154baf61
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
  - path: src/assaymech/schema/assaymech.yaml
    sha256: 6c460886731a10e803c2143a04930d9c3791b722f083d243395a918dbf8f3d85
    role: context
scope:
  description: All claims and fields of one maintained assay, including its method,
    controls, results, limitations, history, source bindings and ontology grounding.
  selection: The owner selected the Chen and Hunter photopigment assay as the complete
    scientific population for this submission.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  exclusions:
  - target: Other assay records in the earlier microbiology submission
    reason: The owner limited this submission to the reviewed pigment assay.
targets:
- target_id: AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
  label: Extraction and HPLC-DAD measurement of bacterial photopigments
  kind: maintained
  record_class: AssayRecord
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
    role: Curated operational assay and inline history
checks:
- check_id: native
  name: Native validation, audit and tests
  status: passed
  required: true
  summary: The pre-save worktree passed native checks. Ten assay records validated
    and pytest reported 308 passed and three skipped.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  command: just check
  exit_code: 0
  expected_exit_code: 0
- check_id: vendored
  name: Governed artifact synchronization
  status: passed
  required: true
  summary: All 22 vendored artifacts matched the pinned revision.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  command: just check-vendored
  exit_code: 0
  expected_exit_code: 0
- check_id: schema
  name: Closed LinkML schemas
  status: passed
  required: true
  summary: The repository validated its closed schemas.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  command: just validate-schema
  exit_code: 0
  expected_exit_code: 0
- check_id: scientific-read
  name: Primary evidence and ontology verification
  status: passed
  required: true
  summary: Read the original article sections, inspected the plotted reference and
    empty-vector traces, and checked the original ontology node against the maintained
    projections.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-method
  - article-results
  - figure-chlorophyll
  - figure-bacteriochlorophyll
  - figure-carotenoids
  - metpo
evidence:
- evidence_id: article-method
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#sec4.1, xml:#sec4.2 and xml:#sec4.3
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The paper identifies the host, cultivation medium and dark growth conditions.
    Section 4.3 places grinding before the ice incubation and distinguishes the changing
    solvent composition from the subsequent constant-composition hold. It identifies
    the detector, wavelengths and pigment reference materials.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: article-results
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#sec2.1, xml:#sec2.2 and xml:#sec2.3
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The results identify chlorophyll a, geranylgeranyl-bacteriochlorophyll
    a, bacteriochlorophyll a, neurosporene and beta-carotene in the stated experiments.
    They provide retention times, absorption spectra and selected amounts expressed
    in molecules per cell.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: article-limitations
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#sec2.1–xml:#sec2.3 and xml:#sec4.2–xml:#sec4.3
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The authors give amounts with ± values. The inspected main article leaves
    the peak-to-amount conversion, injection volume, biological replicate count and
    meaning of ± unspecified. It distinguishes dark cultivation from immediate analysis
    or storage of vacuum-dried extracts.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: figure-chlorophyll
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#fig2, chromatograms and absorption spectra
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The empty-vector comparison lacks the chlorophyll a peak matching the extract
    reference. The sample peak has the expected retention and spectrum.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: figure-bacteriochlorophyll
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#fig3, chromatograms and absorption spectra
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The reference and test traces identify the bacteriochlorophyll forms. The
    empty-vector control lacks corresponding target peaks.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: figure-carotenoids
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10443036/
  locator: JATS xml:#fig5, panels A–C
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The plotted standards support assignments across the chlorophyll, bacteriochlorophyll
    and carotenoid traces. Empty-vector traces can contain other signal and lack peaks
    matching the target assignments.
  snapshot_sha256: 795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d
- evidence_id: metpo
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: /graphs/0/nodes/1522
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The node IRI is https://w3id.org/metpo/2000202 with label produces, type
    PROPERTY and propertyType OBJECT. This verifies the ontology identity and the
    role chosen for a predicate test.
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: record
  kind: record_content
  reference: data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml
  locator: id, record_kind, method, measurement, controls, ontology_groundings, limitations,
    evidence and inline history
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The native record has a stable assay identifier, records pigment identification
    and reported amounts separately, and bounds interpretation to the source's host
    and tested materials. Four curation events have matching sidecars.
  snapshot_sha256: 7cff1581cd977e5f4dd509ee789178c4ae6519b7fbc01b396422a3b675ffb08c
- evidence_id: projection
  kind: record_content
  reference: curation/sources/chen-2023-pmc10443036.json
  locator: locators, six JATS sections and three figures
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: All nine locators resolve in the hashed original article XML. The projection
    attributes phase timing to the methods and control comparisons to the corresponding
    figures.
  snapshot_sha256: 3092af697d31f47b4a822d86877f9439da32ad498d075264d0eb9b3c84219b19
- evidence_id: binding
  kind: record_content
  reference: curation/seed-selection.json
  locator: seed binding for AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The selection binds one primary article and carries no CMM mechanism target
    for this assay.
  snapshot_sha256: df880116cb741b4a53fecf9c201e55a9e72c1cbaf7d4bcf25c8938e356231172
- evidence_id: roles
  kind: record_content
  reference: curation/metpo-role-inventory.json
  locator: METPO:2000202, seed_ids
  accessed_at: '2026-12-11T01:07:09Z'
  support: supports
  summary: The selected assay appears under the produces predicate. The ontology projection
    and source catalogue identify the same upstream node and immutable revision.
  snapshot_sha256: 2afe339ede1088e2d51f6c0aa80929f9917dfbacc03dd0b6ee8120b0f8afe2c5
assessments:
- assessment_id: assay-identity
  area: identity
  topic: Record identity and endpoint
  outcome: supported
  summary: The identifier, filename and assay class describe the extraction and HPLC-DAD
    measurement. Pigment identification and the reported quantities are supported
    endpoints in the tested strain set.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-method
  - article-results
  - record
- assessment_id: separation
  area: evidence
  topic: Chromatography and sample handling
  outcome: supported
  summary: Section 4.3 supports the recorded extraction order, ten-minute incubation
    on ice, 14-minute linear change and 23-minute hold. Sections 4.1–4.2 support the
    separately stated cultivation context.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-method
  - projection
- assessment_id: reference-controls
  area: completeness
  topic: Standards and empty-vector controls
  outcome: supported
  summary: The standard materials and matching spectra support the stated positive
    comparisons. Each of the three figure references supports the absence of matching
    target peaks in the relevant control, allowing for unrelated signal.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-method
  - figure-chlorophyll
  - figure-bacteriochlorophyll
  - figure-carotenoids
- assessment_id: quantities
  area: quantity
  topic: Identification versus reported amounts
  outcome: supported
  summary: The retention times, absorption spectra, example amounts and unit match
    the results. The record attributes amounts to the authors and preserves uncertainty
    about their calculation and the reported ± statistic.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-results
  - article-limitations
  - record
- assessment_id: ontology
  area: grounding
  topic: Exact produces predicate and evidence scope
  outcome: supported
  summary: METPO:2000202 is an object property. TESTS_PREDICATE places it in the correct
    role. Chromatographic observations supply the evidence for the tested pigments
    and amounts.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - metpo
  - roles
  - article-results
- assessment_id: limits
  area: scope
  topic: Interpretation and transferability
  outcome: supported
  summary: The record limits the method to its demonstrated sample context, distinguishes
    cultivation from extract handling, and avoids assigning an organism-wide phenotype
    or CMM mechanism.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - article-method
  - article-limitations
  - binding
  - record
- assessment_id: provenance
  area: provenance
  topic: Source bindings and record history
  outcome: supported
  summary: The paper identity, CC BY 4.0 attribution, pinned METPO node, two source
    projections, selection binding and four history sidecars agree with the maintained
    record. The inspection manifest identifies the exact reviewed file bytes.
  target_ids:
  - AssayMech:bacteriochlorophyll-carotenoid-hplc-pigment-assay
  evidence_ids:
  - record
  - projection
  - binding
  - roles
  - metpo
findings: []
actions: []
limitations:
- The main article leaves the calculation of molecules per cell, injection volume,
  biological replicate count and dispersion statistic unspecified. These gaps limit
  independent reproduction of the numerical yields.
- The control interpretation applies to the named target peaks in the published traces.
  It does not establish a general detection limit.
- The scientific assessment covers the main article and its displayed figures. The
  supplementary tables were outside the evidence used for this assessment.
- The input hashes identify a pre-commit working tree anchored to the main-branch
  revision recorded in source.git_revision.
links:
- https://github.com/CultureBotAI/AssayMech/issues/24
- https://github.com/CultureBotAI/AssayMech/issues/25
- https://github.com/CultureBotAI/AssayMech/issues/26
- https://github.com/CultureBotAI/AssayMech/issues/29
- https://github.com/CultureBotAI/AssayMech/issues/30
- https://github.com/CultureBotAI/AssayMech/issues/31
- https://github.com/CultureBotAI/AssayMech/issues/32
```
