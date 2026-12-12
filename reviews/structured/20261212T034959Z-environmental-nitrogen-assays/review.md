# Independent review of soil and marine nitrogen transformation assays

- Review: 20261212T034959Z-environmental-nitrogen-assays
- Repository: CultureBotAI/AssayMech
- Started UTC: 2026-12-12T03:39:45Z
- Finished UTC: 2026-12-12T03:49:59Z
- Reviewer: Codex independent environmental nitrogen reviewer (independent)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The soil record follows ammonia oxidation to nitrite in isolate C13. The marine record follows labeled dinitrogen production in oxygen-minimum-zone seawater. Both source projections, directed measurement graphs and ontology bindings support these respective endpoints within the conditions and controls of the cited studies.

## Scope And Provenance

All fields, conditions, controls, limitations, directly tested ontology properties and four graph edges in the two proposed environmental nitrogen assay records.

Selection: The scoped branch introduces one soil isolate assay and one marine community assay. Both were reviewed in full.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: working_tree at Git base 7e9a82fd9d503730501eb8a1cd8e2aeef074c4b5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| AssayMech:anammox-15n-isotope-pairing-gc-irms-assay | data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml | maintained | 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox) assay |
| AssayMech:batch-ammonia-oxidation-nitrification-assay | data/assays/batch-ammonia-oxidation-nitrification-assay.yaml | maintained | Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification) kinetic assay |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Repository native gate | passed | True | AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay | The native lint, validation, seed audit and tests passed with 362 tests passing and three skipped. |
| Closed assay schema | passed | True | AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay | The native schema validator passed. |
| Governed file integrity | passed | True | AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay | All 22 governed artifacts matched the pinned upstream revision. |
| Independent source, grounding and graph review | passed | True | AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay | Verified both original XML article identities and all retained section locators, read the selected tables and methods, checked relevant ontology nodes against the pinned upstream original, and traced the four directed edges. |

## Scientific And Domain Assessments

### Identity and directly tested process

identity: supported. Targets: AssayMech:batch-ammonia-oxidation-nitrification-assay.

The named record describes C13 batch ammonia oxidation to nitrite. The direct endpoint supports the oxidizes predicate. The assay investigates the first step of nitrification.

### Measurement graph, cell counts and growth model

graph: supported. Targets: AssayMech:batch-ammonia-oxidation-nitrification-assay.

Both graph edges follow the measured chain from ammonia oxidation to nitrite accumulation to the Griess signal. HEPES-buffered conditions belong to the kinetic experiment. The record distinguishes abundance measurements, activity and yield.

### Community, tracers and isotope readout

identity: supported. Targets: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay.

The marine record concerns mixed-community isotope-pairing measurements. The sampled treatments support scoped oxidation, reduction and production relationships. The record assigns these predicates to an assay that tests the transformations.

### Fixed nitrogen loss, dinitrogen production and readout

graph: supported. Targets: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay.

Both edges follow the path from nitrogen pairing through labeled dinitrogen production to the mass-spectrometric signal. The interpretation identifies dinitrogen as the product. Detection limits, other routes of label conversion and the subset with inhibitor controls bound the inference.

### Locations of experimental and ontology evidence

evidence: supported. Targets: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay.

The ontology evidence establishes property identity. Study-specific observations have study citations at the relevant fields and graph edges. The soil purity and concentration comparisons and the marine tracer and oxygen comparisons describe their own controls.

### Study identities, licences, evidence files and history

provenance: supported. Targets: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay.

The DOI, PMC accession, original-byte digest, source projection and licence match each study. The review includes the maintained records, their native history sidecars, the two source projections, the ontology projection, the schema and the shared inventories.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries

- retain: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay, AssayMech:batch-ammonia-oxidation-nitrification-assay. Both assays belong in an environmental nitrogen transformation cohort. Their separate identities preserve the distinction between the soil isolate nitrite readout and the seawater community isotope readout.

## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| soil-method | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/; JATS sections sec2-1, sec2-3, sec2-4 and sec2-5 | supports | The study measures nitrite and ammonium separately and follows cell counts and amoA abundance in soil archaeon C13. DAPI epifluorescence supplies cell counts. Electron microscopy supplies morphology observations. Separate pH and substrate experiments define the conditions for interpretation. |
| soil-kinetics | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/; JATS sec2-8 and sec3-2, Table 3 | supports | The growth-rate estimate comes from a log concentration slope. The cell activity estimate fits the nitrite trajectory using independently estimated growth and initial cell or gene abundance. Table 3 reports triplicate means and standard errors for the pH 7.5 kinetic experiment. Its cell-based activity, gene-based activity and cell yield match the record. |
| soil-limits | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/; JATS sec3-1, sec3-2, sec4 and Figure 3 | supports | Culture purity was assessed separately from the concentration-series comparison. Counts of aggregates and extracellular DNA can affect abundance estimates. The Results and Discussion describe the 20 mM nitrite response differently, as the record acknowledges. |
| marine-method | https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/; JATS s2c, s2d and Table 1 | supports | The study uses a seawater incubation time series and GC/IRMS isotope measurements. Tracers and added co-substrates vary by treatment. The authors use linear time courses and correct for the initial substrate label fraction. |
| marine-signal | https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/; JATS s3c1, s3d1, Tables 1 and 2 | supports | Labeled dinitrogen accumulated across the sampled oxygen-minimum zones, demonstrating production of dinitrogen. The labeled nitrite and nitrate comparisons tracked changes in doubly labeled dinitrogen. The separate inhibitor comparison involved the highest-oxygen labeled-ammonium samples at two Namibian stations. |
| marine-limits | https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/; JATS s2d, s3d1, s4a and Tables 1 to 3 | supports | The oxygen time series, residual oxygen in control incubations and tracer subsets constrain pathway attribution. The source tables give the reported half-reduction range and display a station-specific inconsistency for two oxygen entries. |
| ontology | https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json; Pinned metpo.json, /graphs/0/nodes/1471, /graphs/0/nodes/1472 and /graphs/0/nodes/1522 | supports | The upstream JSON at the recorded immutable commit matches the original-byte digest. Each retained node matches its projection in full and is an object property. METPO:2000016 denotes oxidizes, METPO:2000017 denotes reduces and METPO:2000202 denotes produces. The anammox phenotype label belongs to a deprecated class. |
| soil-rights | https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/; JATS front/article-meta/article-id and permissions/license | supports | The original XML binds DOI 10.1093/femsec/fiw057 to PMC4830249 and links Creative Commons Attribution 4.0. Its 103,987 bytes reproduce the catalogue digest. |
| marine-rights | https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/; JATS front/article-meta/article-id and permissions/license | supports | The original XML binds DOI 10.1371/journal.pone.0029299 to PMC3247244 and links Creative Commons Attribution 4.0. Its 182,020 bytes reproduce the catalogue digest. |
| native-history | docs/seed-provenance.md; Environmental nitrogen source discussion and its two links to the 2026-12-10 native EDIT sidecars | supports | All seven current sidecars match the inline target and event. Comparing the original and revised native inputs showed that the soil record changed its readout and supporting evidence and the marine record changed supporting evidence and an oxygen-control limitation. Both earlier edits kept their ontology groundings. The documentation clarifies the batch-wide historical wording. |

## Limits And Additional Notes

- The isolate kinetic estimates apply to the stated C13 culture conditions. The reported gene-based and cell-based abundances differ, and the source contains a discrepancy about the nitrite inhibition boundary.
- The marine isotope signals integrate community activity. The source corrects for initial labeling and leaves concurrent isotope dilution uncorrected. The oxygen and inhibitor comparisons represent defined station and tracer subsets.
- No specific CMM mechanism was established for either record. The scope of this review is the two-record cohort.
- Both original XML files were byte-identical to their hash-addressed local shared-library objects. The catalogue returned the matching DOI records. The CLI get operation returned a retrieval error, and no remote publication was needed for these existing sources.
- This review inspected the corrections to issues 48 through 54, 56 and 57 at the recorded source hashes. Each published issue documents the earlier observation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T034959Z-environmental-nitrogen-assays
kind: category
repository: CultureBotAI/AssayMech
title: Independent review of soil and marine nitrogen transformation assays
started_at: '2026-12-12T03:39:45Z'
finished_at: '2026-12-12T03:49:59Z'
reviewer:
  identity: Codex independent environmental nitrogen reviewer
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The reviewer classified part of the parent inventory and independently
    checked these two final records against their primary sources. Other contributors
    wrote the source records, corrections and graphs.
skill: review-yaml-category
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The soil record follows ammonia oxidation to nitrite in isolate C13. The
  marine record follows labeled dinitrogen production in oxygen-minimum-zone seawater.
  Both source projections, directed measurement graphs and ontology bindings support
  these respective endpoints within the conditions and controls of the cited studies.
source:
  git_revision: 7e9a82fd9d503730501eb8a1cd8e2aeef074c4b5
  state: working_tree
  inputs:
  - path: LICENSE-DATA
    sha256: 2882c58da1a9219169aaa234365a464f6ed5cec1b79e9d50b1f2de0c99cd54c9
    role: context
  - path: curation/metpo-role-inventory.json
    sha256: 6ee5e5bc1cfba6d93e88914890749fef2f8385ef76dcae201b439b97acdf6c4b
    role: context
  - path: curation/seed-selection.json
    sha256: c7bcb467cd30ed329cc2c5881a209a216e01de9908cae8fe02ca41331c8364b8
    role: context
  - path: curation/source-catalogue.json
    sha256: 34b87605fab6123c839f05da50236c10e9bc937efb7cdf737564dcf8f1fbf696
    role: context
  - path: curation/sources/kalvelage-2011-pmc3247244.json
    sha256: 7a3f7a8957b630de1740d25b33de89b64efd3e27b20ed07283c85dc2642ffae9
    role: context
  - path: curation/sources/lehtovirta-morley-2016-pmc4830249.json
    sha256: 628f046ca3ec7084c85a1476ecc2f6c4e8d900f052c722dac15203e4bcf9916f
    role: context
  - path: curation/sources/metpo.json
    sha256: 8fb7ef64f02b412c9dfe7fed64d009d0f2f625588d203ac6e8bd9b2e2df93433
    role: context
  - path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
    sha256: ee5b9a094fb1aaa69ddff59bce56775d88217c35e97bd906bc0a22b8194cab84
    role: target
  - path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
    sha256: d37897398a3452da2fec5f3d9c8fc6a52789cd42b88fdbe58166b9951b8cd266
    role: target
  - path: docs/causal-graphs.md
    sha256: f60b483ab02cf4edc14f33da0fef200afe25b541ee6563fe41d23a39bcb89cc0
    role: context
  - path: docs/record-review-profile.md
    sha256: be834e43f9daf332093c830a7b61c2f2237ca32dc8b6118e7a8105af154baf61
    role: context
  - path: docs/seed-provenance.md
    sha256: 488366d7e99249cf16f2996c12f6d93da92fce8a0cb41a4351ea0cc89699e045
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-10T155725Z-assay-microbio-curation-f3044e.yaml
    sha256: 73d018b3cde8f959b1a7cca14ad8a0cc7bdd24bc20d298ec4c52cc1f059ccda9
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-10T163725Z-assay-microbio-curation-4936aa.yaml
    sha256: 6b4d92da813352828c81e702ea9ff9ead36294c97c136d788d49151766625c11
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-12T033939Z-codex-environmental-nitrogen-a0b403.yaml
    sha256: bfb38264ce05578e29f02eb09cd9e9b1a1cbb5eba8b6d90ca49a65879dca62fb
    role: context
  - path: history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-12T034231Z-codex-environmental-nitrogen-8ced20.yaml
    sha256: 57e20a39933159cac4a1196e08f9904894f339cdf411de4c4d6ceaa960f5b5e8
    role: context
  - path: history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-10T133358Z-assay-microbio-curation-f94260.yaml
    sha256: 7dcace1fa88755f8318a7b875adb851c25ba0d56ae18b8ee85e2144dd213f28a
    role: context
  - path: history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-10T141045Z-assay-microbio-curation-2ed916.yaml
    sha256: f0387d34751a697fd778788f478dfca2741300a711c5985b9e0b1b47da93be82
    role: context
  - path: history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-12T033918Z-codex-environmental-nitrogen-7cd09d.yaml
    sha256: 2c66bc741431f6c5c864ec0fd6a434cfbe8bce9ef0cc0a053ce80dd90c45e19e
    role: context
  - path: src/assaymech/schema/assaymech.yaml
    sha256: ea06674cf3996881ebec0b7ac6f60128673a6d7585e225a2a18d6edc3a9fc58b
    role: context
scope:
  description: All fields, conditions, controls, limitations, directly tested ontology
    properties and four graph edges in the two proposed environmental nitrogen assay
    records.
  selection: The scoped branch introduces one soil isolate assay and one marine community
    assay. Both were reviewed in full.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  exclusions:
  - target: Other records in the parent proposal and records previously on main
    reason: These records fall outside the two-record split batch and were excluded
      from this scientific verdict.
targets:
- target_id: AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
  label: 15N isotope-pairing Exetainer GC/IRMS anaerobic ammonium oxidation (anammox)
    assay
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/anammox-15n-isotope-pairing-gc-irms-assay.yaml
    role: Maintained native assay and measurement graph
- target_id: AssayMech:batch-ammonia-oxidation-nitrification-assay
  path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
  label: Batch freshwater-medium Griess/indophenol ammonia-oxidation (nitrification)
    kinetic assay
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/AssayMech
    path: data/assays/batch-ammonia-oxidation-nitrification-assay.yaml
    role: Maintained native assay and measurement graph
evidence:
- evidence_id: soil-method
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/
  locator: JATS sections sec2-1, sec2-3, sec2-4 and sec2-5
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The study measures nitrite and ammonium separately and follows cell counts
    and amoA abundance in soil archaeon C13. DAPI epifluorescence supplies cell counts.
    Electron microscopy supplies morphology observations. Separate pH and substrate
    experiments define the conditions for interpretation.
  snapshot_sha256: a2ecd14200f315dd0b4b2001013c675faf5947ba55a0090a23b6bcde39fd51ba
- evidence_id: soil-kinetics
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/
  locator: JATS sec2-8 and sec3-2, Table 3
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The growth-rate estimate comes from a log concentration slope. The cell
    activity estimate fits the nitrite trajectory using independently estimated growth
    and initial cell or gene abundance. Table 3 reports triplicate means and standard
    errors for the pH 7.5 kinetic experiment. Its cell-based activity, gene-based
    activity and cell yield match the record.
  snapshot_sha256: a2ecd14200f315dd0b4b2001013c675faf5947ba55a0090a23b6bcde39fd51ba
- evidence_id: soil-limits
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/
  locator: JATS sec3-1, sec3-2, sec4 and Figure 3
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: Culture purity was assessed separately from the concentration-series comparison.
    Counts of aggregates and extracellular DNA can affect abundance estimates. The
    Results and Discussion describe the 20 mM nitrite response differently, as the
    record acknowledges.
  snapshot_sha256: a2ecd14200f315dd0b4b2001013c675faf5947ba55a0090a23b6bcde39fd51ba
- evidence_id: marine-method
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/
  locator: JATS s2c, s2d and Table 1
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The study uses a seawater incubation time series and GC/IRMS isotope measurements.
    Tracers and added co-substrates vary by treatment. The authors use linear time
    courses and correct for the initial substrate label fraction.
  snapshot_sha256: fc04b281b79464735ee58850cb21eed091eaae6119399d78aaeb8be65b9bd0ef
- evidence_id: marine-signal
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/
  locator: JATS s3c1, s3d1, Tables 1 and 2
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: Labeled dinitrogen accumulated across the sampled oxygen-minimum zones,
    demonstrating production of dinitrogen. The labeled nitrite and nitrate comparisons
    tracked changes in doubly labeled dinitrogen. The separate inhibitor comparison
    involved the highest-oxygen labeled-ammonium samples at two Namibian stations.
  snapshot_sha256: fc04b281b79464735ee58850cb21eed091eaae6119399d78aaeb8be65b9bd0ef
- evidence_id: marine-limits
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/
  locator: JATS s2d, s3d1, s4a and Tables 1 to 3
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The oxygen time series, residual oxygen in control incubations and tracer
    subsets constrain pathway attribution. The source tables give the reported half-reduction
    range and display a station-specific inconsistency for two oxygen entries.
  snapshot_sha256: fc04b281b79464735ee58850cb21eed091eaae6119399d78aaeb8be65b9bd0ef
- evidence_id: ontology
  kind: authority
  reference: https://github.com/berkeleybop/metpo/blob/800c9d27913158efdf466edf2cd710dbf1ce893f/metpo.json
  locator: Pinned metpo.json, /graphs/0/nodes/1471, /graphs/0/nodes/1472 and /graphs/0/nodes/1522
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The upstream JSON at the recorded immutable commit matches the original-byte
    digest. Each retained node matches its projection in full and is an object property.
    METPO:2000016 denotes oxidizes, METPO:2000017 denotes reduces and METPO:2000202
    denotes produces. The anammox phenotype label belongs to a deprecated class.
  snapshot_sha256: 24fbb07b0e3e4594155750add1e15c77faeadc24e909cdfc8632105687b59946
- evidence_id: soil-rights
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4830249/
  locator: JATS front/article-meta/article-id and permissions/license
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The original XML binds DOI 10.1093/femsec/fiw057 to PMC4830249 and links
    Creative Commons Attribution 4.0. Its 103,987 bytes reproduce the catalogue digest.
  snapshot_sha256: a2ecd14200f315dd0b4b2001013c675faf5947ba55a0090a23b6bcde39fd51ba
- evidence_id: marine-rights
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3247244/
  locator: JATS front/article-meta/article-id and permissions/license
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: The original XML binds DOI 10.1371/journal.pone.0029299 to PMC3247244 and
    links Creative Commons Attribution 4.0. Its 182,020 bytes reproduce the catalogue
    digest.
  snapshot_sha256: fc04b281b79464735ee58850cb21eed091eaae6119399d78aaeb8be65b9bd0ef
- evidence_id: native-history
  kind: record_content
  reference: docs/seed-provenance.md
  locator: Environmental nitrogen source discussion and its two links to the 2026-12-10
    native EDIT sidecars
  accessed_at: '2026-12-12T03:49:59Z'
  support: supports
  summary: All seven current sidecars match the inline target and event. Comparing
    the original and revised native inputs showed that the soil record changed its
    readout and supporting evidence and the marine record changed supporting evidence
    and an oxygen-control limitation. Both earlier edits kept their ontology groundings.
    The documentation clarifies the batch-wide historical wording.
  snapshot_sha256: 488366d7e99249cf16f2996c12f6d93da92fce8a0cb41a4351ea0cc89699e045
assessments:
- assessment_id: soil-identity
  area: identity
  topic: Identity and directly tested process
  outcome: supported
  target_ids:
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - soil-method
  - soil-kinetics
  - ontology
  summary: The named record describes C13 batch ammonia oxidation to nitrite. The
    direct endpoint supports the oxidizes predicate. The assay investigates the first
    step of nitrification.
- assessment_id: soil-signal
  area: graph
  topic: Measurement graph, cell counts and growth model
  outcome: supported
  target_ids:
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - soil-method
  - soil-kinetics
  - soil-limits
  summary: Both graph edges follow the measured chain from ammonia oxidation to nitrite
    accumulation to the Griess signal. HEPES-buffered conditions belong to the kinetic
    experiment. The record distinguishes abundance measurements, activity and yield.
- assessment_id: marine-identity
  area: identity
  topic: Community, tracers and isotope readout
  outcome: supported
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  evidence_ids:
  - marine-method
  - marine-signal
  - ontology
  summary: The marine record concerns mixed-community isotope-pairing measurements.
    The sampled treatments support scoped oxidation, reduction and production relationships.
    The record assigns these predicates to an assay that tests the transformations.
- assessment_id: marine-signal
  area: graph
  topic: Fixed nitrogen loss, dinitrogen production and readout
  outcome: supported
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  evidence_ids:
  - marine-method
  - marine-signal
  - marine-limits
  summary: Both edges follow the path from nitrogen pairing through labeled dinitrogen
    production to the mass-spectrometric signal. The interpretation identifies dinitrogen
    as the product. Detection limits, other routes of label conversion and the subset
    with inhibitor controls bound the inference.
- assessment_id: study-controls
  area: evidence
  topic: Locations of experimental and ontology evidence
  outcome: supported
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - soil-method
  - marine-method
  - marine-signal
  - ontology
  summary: The ontology evidence establishes property identity. Study-specific observations
    have study citations at the relevant fields and graph edges. The soil purity and
    concentration comparisons and the marine tracer and oxygen comparisons describe
    their own controls.
- assessment_id: source-and-history
  area: provenance
  topic: Study identities, licences, evidence files and history
  outcome: supported
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - soil-rights
  - marine-rights
  - soil-kinetics
  - marine-limits
  - native-history
  summary: The DOI, PMC accession, original-byte digest, source projection and licence
    match each study. The review includes the maintained records, their native history
    sidecars, the two source projections, the ontology projection, the schema and
    the shared inventories.
checks:
- check_id: native
  name: Repository native gate
  command: just check
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: The native lint, validation, seed audit and tests passed with 362 tests
    passing and three skipped.
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
- check_id: schema
  name: Closed assay schema
  command: just validate-schema
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: The native schema validator passed.
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
- check_id: vendored
  name: Governed file integrity
  command: just check-vendored
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  summary: All 22 governed artifacts matched the pinned upstream revision.
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
- check_id: research
  name: Independent source, grounding and graph review
  status: passed
  required: true
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  evidence_ids:
  - soil-method
  - soil-kinetics
  - soil-limits
  - marine-method
  - marine-signal
  - marine-limits
  - ontology
  - soil-rights
  - marine-rights
  - native-history
  summary: Verified both original XML article identities and all retained section
    locators, read the selected tables and methods, checked relevant ontology nodes
    against the pinned upstream original, and traced the four directed edges.
boundary_decisions:
- action: retain
  target_ids:
  - AssayMech:anammox-15n-isotope-pairing-gc-irms-assay
  - AssayMech:batch-ammonia-oxidation-nitrification-assay
  rationale: Both assays belong in an environmental nitrogen transformation cohort.
    Their separate identities preserve the distinction between the soil isolate nitrite
    readout and the seawater community isotope readout.
  evidence_ids:
  - soil-method
  - marine-method
  - marine-signal
findings: []
actions: []
limitations:
- The isolate kinetic estimates apply to the stated C13 culture conditions. The reported
  gene-based and cell-based abundances differ, and the source contains a discrepancy
  about the nitrite inhibition boundary.
- The marine isotope signals integrate community activity. The source corrects for
  initial labeling and leaves concurrent isotope dilution uncorrected. The oxygen
  and inhibitor comparisons represent defined station and tracer subsets.
- No specific CMM mechanism was established for either record. The scope of this review
  is the two-record cohort.
links:
- https://github.com/CultureBotAI/AssayMech/issues/48
- https://github.com/CultureBotAI/AssayMech/issues/49
- https://github.com/CultureBotAI/AssayMech/issues/50
- https://github.com/CultureBotAI/AssayMech/issues/51
- https://github.com/CultureBotAI/AssayMech/issues/52
- https://github.com/CultureBotAI/AssayMech/issues/53
- https://github.com/CultureBotAI/AssayMech/issues/54
- https://github.com/CultureBotAI/AssayMech/issues/56
- https://github.com/CultureBotAI/AssayMech/issues/57
notes:
- Both original XML files were byte-identical to their hash-addressed local shared-library
  objects. The catalogue returned the matching DOI records. The CLI get operation
  returned a retrieval error, and no remote publication was needed for these existing
  sources.
- This review inspected the corrections to issues 48 through 54, 56 and 57 at the
  recorded source hashes. Each published issue documents the earlier observation.
```
