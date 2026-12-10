# Infrastructure intake

This candidate ledger does not start a goal or authorize execution.

<!-- mech-infra-tasks:start -->
```yaml
schema_version: '1.0.0'
tasks:
  - task_id: assay-causal-graphs
    summary: Native evidence-backed assay causal graph representation and corpus coverage
    status: open
    issue_url: https://github.com/CultureBotAI/AssayMech/issues/12
    disposition: Implementing native schema, integrity validation, sourced record graphs and review under the user-authorized causal-graph goal.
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
