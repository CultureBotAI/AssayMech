# Assay causal graphs

`causal_graph` in the native assay schema describes signal generation: the
biological or chemical process, its material/state intermediates, and the
observable readout. It is a directed acyclic explanation, not a statistical
causal model, a protocol execution order, or an organism phenotype observation.
The field is optional for compatibility; coverage is assessed separately from
structural validity. An absent graph is unfinished curation, not a negative result.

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
