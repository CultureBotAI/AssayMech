# Assay causal graphs

`causal_graph` in the native assay schema describes signal generation: the
biological or chemical process, its material/state intermediates, and the
observable readout. It is a directed acyclic explanation, not a statistical
causal model, a protocol execution order, or an organism phenotype observation.
The field is optional for compatibility; coverage is assessed separately from
structural validity. An absent graph is unfinished curation, not a negative result.
The corpus coverage test requires a graph on every current assay record.

Each node has a local `node_id`, label and kind (`PROCESS`, `MATERIAL`, `STATE`,
or `READOUT`). Each edge has a local `edge_id`, source and target node IDs,
relation, mechanistic claim, conditions, and at least one native `EvidenceItem`
with a precise source locator. `PRODUCES` links a process to its product;
`CAUSES` states a conditional causal transition; `DETECTED_AS` links a cause
to a physically generated readout. It must not encode reverse inference from
a signal to an unmeasured biological mechanism.

Graph scope and limitations are required. A concept may describe a specific
detection variant without becoming an operational assay. Scope the variant
explicitly and retain gaps in complete protocol parameters and performance.
Do not infer transport pathways from elemental localization, mineral identity
from Fe(II), or whole-process recovery from filtered-leachate analysis.

The native validator rejects duplicate IDs/pairs, absent endpoints, self-edges,
cycles, unused nodes, nonterminal readouts, and inappropriate detection edges.
Every node must participate in a path to a readout and at least one process
must be represented. Closed LinkML validation also rejects missing evidence,
conditions, scope, limitations and unknown nested fields. These gates establish
representation integrity; scientific support still requires reading the sources
and reviewing each causal claim within its conditions.

Curate through `just new-history` (dry run, then `--apply`), retain source
projections and checksums in the source catalogue, and run `just check` and
`just check-vendored`. Keep copyrighted source bodies in private research
storage. The graph's evidence uses the same source-binding audit as the rest of
the record.

## December 2026 evidence coverage

The December 2026 graph review covered the ten records present after the
pigment assay merged: six microbial characterization concepts and four microbe-based
operational methods. All are in scope; none
was excluded because its category is bioprocessing, biotransformation or
bioaccumulation. No new assay identities or organism outcomes are added.

ASM's catalase, oxidase, indole, urease and paired MR/VP protocols supply the
concept detection chemistry. The source catalogue retains page/section locators,
curator paraphrases and publisher PDF hashes. The urease record cites pages
1–4 of Brink's 2010 ASM PDF. Earlier review bundles retain the hash of the
Tavily text extraction that reviewers used when the legacy PDF URL returned 404.

The three CMM-linked operational graphs reuse the pinned primary studies and preserve
their fraction and endpoint boundaries. The Bi graph starts at preparation of
Bi-containing sections; it does not invent a cellular import pathway. The
oxidase graph explicitly includes cytochrome c between oxidase turnover and
TMPD oxidation. MR/VP graphs retain their distinct chemical endpoints.

Review the edge evidence and conditions individually: a complete graph count
or passing schema is not by itself proof of scientific support.

The [independent re-review](../reviews/structured/20261210T084811Z-independent-assay-causal-rereview/review.md)
assesses all nine records and 24 edges. Its predecessor preserves the initial
minor source-locator finding; the successor records the correction and its
resolution without rewriting the earlier review.

The pigment HPLC graph added after PR 34 traces extraction to a clarified
pigment solution, C18 chromatographic separation and diode-array absorbance
detection. It stops at the measured optical readout: the source does not specify
the conversion to molecules per cell. Retention times and spectra are interpreted
together with authentic standards; GG-BChl a and BChl a share an absorbance
spectrum. This graph does not assert biosynthetic flux or photosynthetic function.
Its evidence is the original Chen and Hunter JATS XML identified in
[seed provenance](seed-provenance.md).

The [ten-record follow-up review](../reviews/structured/20261211T040032Z-independent-ten-assay-causal-review/review.md)
([authoritative YAML](../reviews/structured/20261211T040032Z-independent-ten-assay-causal-review/review.yaml))
assesses the new graph and carries forward the unchanged nine-record findings
with explicit lineage. It also resolves the operational edge-study binding
defect found during the merge review.

### Environmental nitrogen assays

The soil archaeon graph follows ammonia oxidation through nitrite accumulation
to its colorimetric readout. The seawater graph follows isotope pairing through
the production of labeled dinitrogen to its GC/IRMS signal. Each graph carries
the controls and interpretation limits of its own study.
