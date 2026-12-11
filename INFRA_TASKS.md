# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: operational-graph-study-binding
    summary: Apply operational primary/secondary study bindings to causal-edge evidence
    status: resolved
    issue_url: https://github.com/CultureBotAI/AssayMech/issues/40
    disposition: Operational graph edges now enforce the assay's declared primary/secondary studies and count edge-only secondary use. Independent re-review confirms the fix; both regressions fail without it. Full native checks pass with 353 tests and three empty-parameter skips. PR 14 remains draft and unmerged.
  - task_id: assay-causal-graphs
    summary: Native evidence-backed assay causal graph representation and corpus coverage
    status: resolved
    issue_url: https://github.com/CultureBotAI/AssayMech/issues/12
    disposition: Implemented for all ten records with edge evidence, native validation, history and catalogue rendering after merging main's reviewed pigment assay. Independent review covers the original nine and the pigment graph; the protocol-locator and operational study-binding findings are fixed. Full gates pass; PR 14 remains draft and unmerged.
```
<!-- mech-infra-tasks:end -->

Component deferrals and prerequisites are recorded in workflow/mech-template.json.

## assay-causal-graphs

The 2026-12-10 causal-graph preflight inspected the native schema and all nine
assay records, including hidden and ignored repository files. No graph class or
record graph existed; the shared module's causal-graph references were examples
of discussion anchors, not graph definitions. Local support belongs in
`src/assaymech/schema/assaymech.yaml`; governed payloads and pins stay intact.
The current work is a directly authorized branch task, not activation of the
inert recurring workflow candidate.

Implementation and nine-record curation are retained on PR
https://github.com/CultureBotAI/AssayMech/pull/14. Independent review found one
minor protocol-locator coverage issue (#13); its history-backed correction was
validated and independently re-reviewed in
`reviews/structured/20261210T084811Z-independent-assay-causal-rereview/`.
The full local gate passed 305 tests (three empty skill-frontmatter parameter
sets skipped); all 22 governed artifacts match their pin, template validation
passes, and the generated nine-record catalogue passes its link/hash checks.
This local resolution does not claim a merge or completed GitHub CI.

## 2026-12-11 main integration and operational-graph-study-binding

Merge `1764dec000038d1ece008bff83568c85c64158ec` incorporates main at
`1ae135bb23f488d782409e38dc9ec564a8e1c620`, retaining both parent histories.
Commit `85d046a0be7f354019337ae7ef2123207526f920` adds the pigment assay's
extraction, C18 separation and diode-array detection graph through the native
history writer. All ten records have graphs (37 nodes, 27 edges); the original
nine record files and the pigment assay's earlier history remain unchanged.

Independent review found that operational graph edges bypassed main's declared
study bindings, tracked in [issue 40](https://github.com/CultureBotAI/AssayMech/issues/40).
The guard now rejects undeclared studies and accounts for declared secondary
sources used only on an edge. Two focused regressions pass with the fix and fail
in a fresh process with the guard removed from an isolated package copy.
Independent re-review reproduced the rejection and accepted the declared-source
case. The full local suite and strict CI at `85d046a` pass 353 tests with three
empty-parameter skips; the reviewer also passed 93 focused tests. Governed and
template checks pass, and the catalogue has ten records and eleven valid pages.
Final review/status commits retain their own latest-head CI requirement.
The retained [ten-record scientific review](reviews/structured/20261211T040032Z-independent-ten-assay-causal-review/review.md)
and [merge/fix review](reviews/adversarial/20261211-assay-causal-main-sync.md)
record the coverage, limitations and finding dispositions.
