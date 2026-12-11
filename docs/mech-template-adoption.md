# Mech template candidate

This branch prepares AssayMech's reusable infrastructure from immutable CLAW source
`f6a00874ed153154feb26918933f2cd8110c5ec8`. The adoption receipt records candidate state and exact
component/configuration hashes. It is not proof of adoption on main or runtime
installation. New merge, governance release and runtime activation decisions are
separate.

The six shared skills provide queue review, authorized issue resolution,
workflow adaptation, identifier policy and structured record/cohort review. Native scientific
curation remains in `.claude/skills/curate-assay/SKILL.md`. The initial template
adoption left native identifiers, evidence, schemas, writers and history unchanged;
the later graph extension is documented below. `workflow/mech-template.json` records
an explicit decision and prerequisite evidence for every canonical component.
The stale sealed fleet capability declarations are not rewritten by this PR.

`workflow/mech-workflow.yaml` binds native skills to hash-pinned parent/schema
snapshots. The graph stage has a validated native adapter as of candidate profile
1.1.0; the protein-example stage remains blocked on its native adapter.
Enabled stage bindings describe candidate applicability, not authorization to
execute them. No runtime service or cycle is installed or activated. Existing
freshness artifacts, pending work, governance pin/dependency and release policy
remain separate and unchanged.

Run `just check-template` for source/currentness, managed content and profile
validation. It uses the separately pinned template tool in an isolated uv
environment, leaving the governed project dependency untouched. Native gates
remain `just check` and `just check-vendored`. CI runs both independently.

For an update, inspect the new immutable canonical source and its baseline,
review component decisions, preview the plan, apply through the shared tool,
review the diff, run native checks and hosted CI, prove an unchanged repeat run,
and obtain independent review. A conflict in an owned managed region must be
resolved through canonical review; local scientific extensions stay outside it.
Keep source_ref, this guide and the check-template recipe synchronized in the
reviewed update. Do not move the governed pin for a template-only update.

Rollback by reverting the reviewed adoption/update commit on an owned branch
and rerunning native gates. Preserve all scientific changes made since adoption;
never reset the checkout or remove unrelated records/history. Parent/profile
changes need their own next-cycle activation decision if a runtime is later
adopted. This PR grants no merge or activation authority.

## Candidate profile 1.1.0 — causal graph support

The 2026-12-10 update resolves the native graph prerequisite tracked in
[issue 12](https://github.com/CultureBotAI/AssayMech/issues/12). It changes only
the candidate profile version and graph-stage applicability, adds graph
curation guidance to the existing native skill, and synchronizes repository-specific
workflow guidance. All nine records were curated
through the native writer and independently reviewed; the locator finding in
issue 13 was corrected and re-reviewed. Native checks passed 305 tests with
three empty parameter sets skipped; governed, source, history and site checks
also passed. `just check-template` validates the candidate against its unchanged
hash-pinned parent/schema.

Compatibility: schema version, parent pins, stage order and other applicability
states remain unchanged. No supervisor status, active effective profile, cycle,
service, governance pin or dependency is changed. Activation is reserved for a
verified future cycle boundary if the candidate is adopted; this directly
authorized branch task supplies no active cycle number or runtime activation.

Supporting immutable bytes (curated implementation and re-review):

| Path | SHA-256 |
| --- | --- |
| `src/assaymech/schema/assaymech.yaml` | `5568a816660b6e278619bda7a854add8742ce0d2abde0064a1e712903ebf279c` |
| `src/assaymech/validate.py` | `ced37a8093a53700618502404d6303463d1f788e536d45f3b02c547a923b1f3b` |
| `src/assaymech/cli.py` | `4f7ce9ad2b92e6365c1e3f14c400d7674a077261cec806c958475a2c84f0723a` |
| `tests/test_causal_graphs.py` | `e8e183ea099c4fbcfb209247b24cb02ecb8433ff78e9c8f2e424917a2b3531b7` |
| `reviews/structured/20261210T084811Z-independent-assay-causal-rereview/review.yaml` | `7345d95b0dff9f0a30338479b6f2d7770b3e9beb06ac1748df5f58d307fb13fd` |
