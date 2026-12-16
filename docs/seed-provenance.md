# Assay scope and provenance

The corpus contains six named METPO assay concepts, three CMM-linked operational
assays, a pigment assay and two environmental nitrogen assays. Four links identify mechanisms in
four CMM records. The iron and ferrihydrite links describe the same Ax17 experiment.

| Records | Grounding | What the record establishes |
| --- | --- | --- |
| Indole, methyl red, Voges-Proskauer, catalase, oxidase, urease | Six METPO assay parent classes | Assay identity and available conceptual method/readout; no organism outcome or complete protocol |
| Nd bioleachate ICP-MS | Explicit METPO gap; CMM neodymium mechanism | Filtered-leachate Nd in a laboratory synthetic-phosphate experiment |
| Ax17 extracted Fe(II) ferrozine | METPO reduces object property; CMM iron and ferrihydrite mechanisms | Extraction-defined Fe(II), with abiotic controls; no mineral identity |
| Fusarium intracellular Bi TEM-EDS | METPO accumulates object property; CMM bismuth mechanism | Intracellular elemental localization; no bulk uptake capacity or molecular-phase assignment |
| Pigment HPLC with diode-array detection | METPO `produces` object property | Chromatographic identity and reported amounts of extracted pigments in the strains studied |
| Soil archaeal ammonia oxidation | METPO `oxidizes` | Nitrite accumulation during the first step of nitrification in strain C13 |
| Marine anaerobic ammonium oxidation | METPO `oxidizes`, `reduces` and `produces` | Labeled dinitrogen production in marine community tracer studies |

`ASSAY_IDENTITY` is reserved for the six selected assay classes. Positive and
negative outcome classes are distinct entities. The Gram-stain node is a
phenotype. The terms `oxidizes`, `reduces`, `produces` and `accumulates` are object properties. A process
predicate can be tested by an assay; it is not that assay's identity.
The 23-row METPO inventory retains all six selected parents, their twelve
outcome classes, the Gram-stain phenotype and the four process predicates. It
is a bounded selection and does not claim to catalogue every assay in METPO.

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

Chen and Hunter identified extracted pigments by retention time and absorbance
spectra and reported amounts per cell. The main article leaves the conversion
from chromatographic signal to molecules per cell, the replicate count and the
dispersion statistic unspecified. The assay tests pigment
production in the strains studied. [Primary study](https://doi.org/10.1021/acssynbio.3c00237)

The catalogue's original-source checksum is for the 96,937-byte JATS XML
returned by NCBI EFetch for PMC10443036. Its SHA-256 is
`795cdba83950905d7f5745efa6e20fe953ab4ea72b4790704ff9476836201e3d`.
[Retrieve the original XML](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10443036&retmode=xml)

The 14:10 UTC history entry on December 10, 2026 uses a batch-wide description.
For the pigment assay, that edit revised the record and method evidence to
distinguish the medium description in section 4.1 from the assay conditions in
section 4.2. The entry's chemical-tolerance wording describes the batch.
Both pigment snapshots carry the same ontology groundings.
[Original pigment history entry](../history/records/bacteriochlorophyll-carotenoid-hplc-pigment-assay/2026-12-10T141030Z-assay-microbio-curation-7705df.yaml)

### Historical pigment review inputs

The original reviewer assessed `data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml` at the head of PR #15. The two files below preserve the exact bytes before and after that reviewer's corrections. Both are historical evidence. The maintained [pigment assay](../data/assays/bacteriochlorophyll-carotenoid-hplc-pigment-assay.yaml) incorporates later review. [Original review comment](https://github.com/CultureBotAI/AssayMech/pull/15#issuecomment-7602624397)

| Historical version | Source commit | SHA-256 of record bytes |
| --- | --- | --- |
| [Input assessed by the reviewer](../reviews/evidence/pr15-pigment/reviewed-input.json) | `ea926ce1853ce47eb708171408e1db6f2e99a25f` | `21fcd3de9596ee245e57e2e66e7c67ee5bad4c2dce6fe2ed80c26a1e74fca804` |
| [Output of the reviewer's corrections](../reviews/evidence/pr15-pigment/corrected-output.json) | `243d2197cbb6c88bbc5615090b4225766d0cad48` | `ba22a708fe991654696bdd52ce72416ed888d646374fb17ed6f84d48fc5f5cc8` |

The input checksum is the pigment target's entry in `source.inputs` of review `20261210T222424Z-pr15-evidence-and-release-review`. The output checksum comes from the corrected Git blob. The correction removed a pigment-color mapping, recorded that the paper leaves the dispersion statistic unspecified, and placed the reported dark conditions at cultivation. [Grounding finding](https://github.com/CultureBotAI/AssayMech/issues/24) · [Dispersion finding](https://github.com/CultureBotAI/AssayMech/issues/25) · [Light-exposure finding](https://github.com/CultureBotAI/AssayMech/issues/26)

PR #34 subsequently published a further revision in `1ae135bb23f488d782409e38dc9ec564a8e1c620`. Run `uv run --locked pytest -q tests/test_pigment_review_provenance.py` from a full-history clone to verify both archived digests, the sequence of native edit events through #34, and every input declared by #34's independent review. The historical source commit IDs above identify the versions inspected. The check reads the archived bytes and permanent main history. The three full-catalogue reviews on PR #15 have a separate history dependency. [Independent pigment review](../reviews/structured/20261211T010709Z-pigment-hplc-record/review.md) · [PR #15 provenance finding](https://github.com/CultureBotAI/AssayMech/issues/16)

## Environmental nitrogen studies

Lehtovirta-Morley et al. followed nitrite formation in the soil archaeon C13.
The record distinguishes the chemical readout from the cell and gene counts.
[Study](https://doi.org/10.1093/femsec/fiw057) · [Original XML](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4830249&retmode=xml)

Kalvelage et al. measured labeled dinitrogen in oxygen-minimum-zone water from
off Namibia and Peru. The interpretation depends on the tracers and controls
used for each incubation. [Study](https://doi.org/10.1371/journal.pone.0029299) · [Original XML](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3247244&retmode=xml)

Two historical edit entries use batch-wide descriptions. The December 10 C13
edit revised the measurement readout and supporting evidence. The marine edit
revised the oxygen-control limitation and supporting evidence. In each case,
the earlier and later record versions carry the same ontology groundings.
[C13 event](../history/records/batch-ammonia-oxidation-nitrification-assay/2026-12-10T141045Z-assay-microbio-curation-2ed916.yaml) · [Marine event](../history/records/anammox-15n-isotope-pairing-gc-irms-assay/2026-12-10T163725Z-assay-microbio-curation-4936aa.yaml)

## Offline checks and their limits

`curation/source-catalogue.json` records original-byte SHA256 values, source
URLs, immutable repository pins, projection hashes and rights provenance.
`curation/sources/` contains compact selected-source projections. METPO and CMM
objects preserve source fields; article projections are explicitly curator
paraphrases with HTML, JATS XML section and figure, PDF page/section, or worksheet locators. Full articles
and the original workbook remain in durable private research state outside this
repository. Their digests make the reviewed input explicit; projection hashes
check local integrity, not remote authenticity.

`just audit-seed` runs offline. It checks the reviewed initial identity set,
source roles, per-field ontology-concept identity binding, exact target evidence
binding, CMM bibliography-to-primary-
study correspondence, source licences, selected study scopes (including operational
causal-edge evidence) and source
projection hashes. It rejects real outcome/phenotype classes used as assay
identity, unrelated valid study citations, substituted CMM targets and
noncanonical JSON Pointer indices. It does not prove that prose is scientifically
correct or that a protocol is complete. Independent scientific review must
consult the cited original sources; the retained paraphrases are not independent
evidence of their own accuracy. New seed scope requires deliberate extension
of the reviewed inventory and the audit contract.

Data attribution and source-specific rights are in `LICENSE-DATA`. Neither a
CMM data license nor AssayMech's annotation license is inherited by a cited
primary paper. The Dodge article has no established CC license in this seed.
