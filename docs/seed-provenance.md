# Assay corpus: scope and provenance

The reviewed corpus contains 197 records: six named METPO assay concepts, three
operational assays drawn from primary CMM literature, and 188 operational
microbiology characterization assays drawn from 162 verified open-access primary
JATS XML articles. There are no imported organism-level test results. Four links
identify selected mechanisms in four CMM records; the iron and ferrihydrite
links describe the same Ax17 experiment. The 188 microbiology characterization
records carry explicit `cmmmech` research gaps (`cmm_targets: []`) and never
infer CMM bindings from chemical names alone.

| Records | Grounding | What the record establishes |
| --- | --- | --- |
| Indole, methyl red, Voges-Proskauer, catalase, oxidase, urease (6 concepts) | Six METPO `ASSAY_IDENTITY` parent classes | Conceptual assay identity and conceptual method/readout; no organism outcome or complete protocol |
| Nd bioleachate ICP-MS, Ax17 extracted Fe(II) ferrozine, Fusarium intracellular Bi TEM-EDS (3 CMM operational assays) | Explicit METPO gap or METPO `reduces`/`accumulates` object properties; four CMM mechanisms | Scoped laboratory bioleaching, extraction-defined Fe(II), and intracellular Bi localization endpoints |
| Microbiology operational assays (188 operational records across staining/morphology, chemotaxonomy, colony/SEM morphometry, motility/biofilm/coaggregation, named biochemical tests, carbohydrate/nitrogen/sulfur/hydrolysis/enzyme panels, biogeochemical redox/fermentation/syntrophy/phototrophy/EET, growth/viability/enumeration/phage/HGT/AST/persisters, physiological/radiation/stress limits, host-interaction/virulence, and environmental/biosurfactant screens) | Pinned METPO `ASSAY_IDENTITY` (operational realizations of the 6 named tests), 39 `MEASURES_PHENOTYPE` classes, 29 `TESTS_PREDICATE` object properties, or explicit `metpo` research gaps where METPO has no term | Sourced operational method, measurement readout, verified controls (or explicit `controls` gap), and explicit methodological limitations; no organism-level test results |

`ASSAY_IDENTITY` is reserved strictly for the six selected METPO assay classes
(`METPO:1005010`, `1005013`, `1005016`, `1007080`, `1007081`, `1007082`).
Positive, negative, binned, and host-specific outcome classes (30 retained
`OUTCOME_CONCEPT` rows with `disposition: CONTEXT_ONLY` and empty `seed_ids`)
are distinct entities and cannot serve as assay identities or seeded groundings.
Phenotype and metabolism classes (39 `MEASURES_PHENOTYPE` rows, including
`METPO:1000697` `gram stain`, `METPO:1007089` `coagulase activity`,
`METPO:1005025` `hemolysis`, `METPO:1000701` `motility`, `METPO:1000870`
`sporulation`, `METPO:1000127` `GC content`, `METPO:1004000` `pathogenic to host`,
physiological growth ranges, stress/radiation tolerances, biogeochemical/metabolic
classes such as `Electron transfer`, `Acetogenesis`, `Methanogenesis`,
`Fermentation`, `Syntrophy`, and `METPO:1005039` `nitrogen fixation` — modeled as
`MEASURES_PHENOTYPE` because the schema's `GroundingRelation` enum has no
separate `MEASURES_PROCESS` relation for METPO `biological process` classes)
and object properties (29 `TESTS_PREDICATE` rows) are distinct from assay
identities. The 104-row METPO inventory is a reviewed bounded curation inventory
at the pinned METPO commit.

## Immutable repository sources

METPO is pinned to commit `800c9d27913158efdf466edf2cd710dbf1ce893f` of
`berkeleybop/metpo`, using `metpo.json`. This is a commit pin, not a claim
that the ontology was released on that commit date. The latest release observed
during source discovery was `2026-06-12`; the seed cites the exact chosen commit
at every grounding. Source nodes retain original JSON Pointer indices. The
source JSON represents object properties with `type: PROPERTY` and
`propertyType: OBJECT`; the assay schema represents that pair as
`OBJECT_PROPERTY`.

CMMMech is pinned to current main observed during discovery,
`df061de720fb9884dcc6e41369a3049cef52a059`. Repository identity was resolved
through CLAW's `RepositorySettings`. An untruncated GitHub tree and all 698
record paths were inspected at that commit through a read-only snapshot. The
local checkout was not treated as current main. The selected source projections
retain parent IDs, exact mechanism indices, mechanism fields and cited source
bibliography. Unused protein examples are deliberately omitted. No endpoint is
inferred from a material name alone.

## Primary-method boundaries

Marecos 2025 is the publisher article at DOI `10.1038/s42003-025-08061-4`,
section `Sec16`, and Supplementary Data 4, sheet `4A`, cell `B2`. The study's
reported mass-normalized response is labelled micrograms Nd per gram NdPO4.
It is not a recovered fraction. Mon2 contains monazite-Nd and rhabdophane-Nd;
the assay does not reinterpret it as pure monazite. Filtration occurs after
leaching; the paper does not establish that the contacting lixiviant is
cell-free. Failed Europe PMC and CAPTCHA fetches are excluded from the source
catalogue; the successful publisher HTML and supplemental workbook supplied
the retained digests.

Sklute 2023 is DOI `10.3389/fmicb.2023.1272245`, Methods and Results sections
`s2` and `s3`. Oxalate dissolution precedes ferrozine measurement. The Methods
specifies 0.22 micrometre filtration before dissolution; the Results uses
0.2 micrometre wording. The record preserves that limitation rather than
silently reconciling it. Fe(II) supplementation and cysteine require the matched
uninoculated controls. Mineral identity requires other analyses.

Dodge and Wackett 2005 is DOI `10.1128/AEM.71.2.876-882.2005`, PMC546758,
sections `sec7` and `sec15`. The microscopy preparations use 96-hour cultures
and approximately 60 nm sections. Salicylate-grown control granules lack
detected Bi in the reported comparison. The beam spot is larger than a
granule, and localization neither establishes a unique Bi compound nor
quantifies whole-biomass uptake. This record does not conflate the microscopy
assay with the paper's separate soluble-Bi time course.

## Offline checks and their limits

`curation/source-catalogue.json` records original-byte SHA256 values, source
URLs, immutable repository pins, projection hashes and rights provenance across
all 171 retained sources (METPO, four CMM records, four initial CMM primary
articles/workbooks, and 162 open-access microbiology JATS XML primary articles).
`curation/sources/` contains compact selected-source projections. METPO and CMM
objects preserve verbatim source fields; article projections are explicitly
curator paraphrases with precise HTML (`html:#...`), worksheet (`xlsx:...`), or
canonical JATS XML section (`xml:#<id>`) locators. Full paper HTML, JATS XML,
and workbooks remain in durable private research state outside this repository.
Their digests make the reviewed input explicit; projection hashes check local
integrity, not remote authenticity.

`just audit-seed` runs offline. It checks the reviewed METPO role inventory
(104 rows across `ASSAY_IDENTITY`, `MEASURES_PHENOTYPE`, `TESTS_PREDICATE`, and
context-only `OUTCOME_CONCEPT`), symmetric `seed_ids` correspondence with actual
record groundings, per-field ontology-concept identity binding, exact target
evidence binding, operational study binding across record, method, measurement,
and control evidence (with explicit `secondary_references` declarations),
top-level and per-record CMM bibliography-to-primary-study correspondence,
source licences (including omission of `source_license` when a CC version or
license is unestablished, as for `dodge2005` and `fulweiler2015`), non-orphan
catalogue sources, canonical JSON Pointer, `xml:#<id>`, `html:#<id>`, and
`xlsx:<sheet>!<cell>` locator syntax, and source projection hashes. It rejects
real outcome/phenotype classes used as assay identity, stale or missing METPO
`seed_ids`, unrelated or undeclared study citations in methods or controls,
substituted CMM targets, orphaned catalogue entries, malformed locators, and
noncanonical JSON Pointer indices. It does not prove that prose is
scientifically correct or that a protocol is complete. Independent scientific
review must consult the cited original sources; the retained paraphrases are
not independent evidence of their own accuracy. New corpus scope requires
deliberate extension of the reviewed inventory and the audit contract.

Data attribution and source-specific rights are in `LICENSE-DATA`. Neither a
CMM data license nor AssayMech's annotation license is inherited by a cited
primary paper. The Dodge (2005) article has no established CC license and the
Fulweiler et al. (2015) XML states CC BY without an explicit version number;
both retain explicit `rights_note` entries with `source_license` omitted. Three
non-commercial or share-alike/no-derivatives open-access sources (`pozo2024`
`CC-BY-NC-4.0`, `yangzom2019` `CC-BY-NC-SA-4.0`, and `gupta2022`
`CC-BY-NC-ND-4.0`) retain exact per-source SPDX labels and contain only factual
curator paraphrases without redistributing or relicensing original article text
or figures.
