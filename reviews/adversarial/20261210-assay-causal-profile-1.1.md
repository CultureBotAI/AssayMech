# Independent supplemental review: candidate workflow profile 1.1.0

Outcome: pass; no confirmed findings. The reviewer did not author or modify the four reviewed files. This supplements the earlier [implementation review](20261210-assay-causal-implementation.md) and [passing scientific re-review](../structured/20261210T084811Z-independent-assay-causal-rereview/review.md); it does not replace them.

Reviewed at 2026-12-10T08:54:46Z, against base revision `d58c87c764e674a24c5907829b2504974ceef1d6` and the following uncommitted input bytes:

| Path | SHA-256 |
| --- | --- |
| `workflow/mech-workflow.yaml` | `bc3591ca5d7b854aee64c68eaf699a81dabc56623c8153f35c61d79c96ab01a8` |
| `.claude/skills/curate-assay/SKILL.md` | `b1a5c75afa2b7d80c8347edc61e202fb021f99e99cae8af7f11511b2316155e6` |
| `.claude/skills/evolve-mech-workflow/SKILL.md` | `851e30412e0d4a6b986ce639a3e826ac1a108f1071bc6c686defa30714678169` |
| `docs/mech-template-adoption.md` | `cf1364f7d5681eb33cda2999329c3ef20dfc4bbb691508fb8e6cb57c87f1e43c` |

The profile changes only its version and the causal_graphs applicability/reason. Native graph representation, edge evidence, integrity validation and history-backed curation support enabling that candidate stage. The other applicability states, parent/schema pins and seven-stage order remain unchanged. The guidance preserves concept versus operational scope, source evidence, endpoint limits and the prohibition on reverse causal inference from readouts. The adoption guide records issue 12, rationale, compatibility and future-boundary-only activation; no runtime or merge authority is introduced.

Independent checks confirmed both parent/schema hashes, all bound skill paths, all five supporting hashes in the adoption guide against current and committed bytes, and all six unchanged canonical regions in the workflow skill. The reviewer read issue 12's current title/body and checked its scope against the implemented adapter. An optional wording ambiguity in the repository-specific workflow guidance was clarified before this final review; no finding remains.

Author-run completed validation was inspected and attributed: `just check-template` exited 0 with a valid profile; the focused skill checks reported 38 passed and 3 empty-parameter-set skips. The author confirmed the fresh combined chain exited 0. Retained log fingerprints:

- `check-template-profile-1.1.log`: SHA-256 `030e0eb537ed201122f757ff08dd76518dd507fd0d533ace868188fbeeb72c7f`.
- `check-skills-profile-1.1.log`: SHA-256 `41a3cd0c8cea7154a4c6769a3de16de096787c2e8d93eb79206d03690af2be91`.

All nine current assay record hashes still exactly match the passing scientific review. The four-file diff contains no scientific record, code, schema, governed content or dependency change, so no replacement scientific bundle was needed. This review assesses candidate content and repository consistency; it does not certify external supervisor state or activate a runtime. Existing scientific and source-representation limitations remain in the linked scientific review.
