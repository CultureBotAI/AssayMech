# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: operational-graph-study-binding
    summary: Apply operational primary/secondary study bindings to causal-edge evidence
    status: open
    issue_url: https://github.com/CultureBotAI/AssayMech/issues/40
    disposition: Independent merge review found graph edges omitted from main's study allowlist. A guard and regressions are implemented; full gates and independent re-review remain required.
  - task_id: assay-causal-graphs
    summary: Native evidence-backed assay causal graph representation and corpus coverage
    status: resolved
    issue_url: https://github.com/CultureBotAI/AssayMech/issues/12
    disposition: Implemented for all nine records with edge evidence, native validation, history and catalogue rendering. Independent re-review resolves the protocol-locator finding. Local checks pass; PR 14 awaits GitHub checks and the user's merge decision.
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
