# Layout and feedback in installed entries (#343)

**Decision.** Swap the two passages in [Bauhaus](../../../../skills/aesthetic-literacy/aesthetics/bauhaus.md) and [Chinoiserie](../../../../skills/aesthetic-literacy/aesthetics/chinoiserie.md). Preserve their wording. In each research table Spatial precedes Motion. The distributed entries list Motion first. Matching each row by name exposed the same error twice.

| Named findings | Spatial | Motion |
| --- | --- | --- |
| [Bauhaus](../../../../knowledge/aesthetics/bauhaus.md#claim-to-artifact-map-and-confidence) | Asymmetric groups and repeated fields | Immediate state changes are a proposal. Historical speed and easing remain unknown. |
| [Chinoiserie](../../../../knowledge/aesthetics/chinoiserie.md#claim-to-artifact-map-and-confidence) | Edge ornament and open reserves, including quiet treatments | Transitions are optional design choices. No reveal, parallax or branch timing was measured. |

The [focused checks](../../../test_installed_dimensions.py) failed on each released pairing. With just Bauhaus repaired, the cross-entry check flagged Chinoiserie for human review. All three passed after the second swap. The review check looks for two distinct passages matching opposite rows in the same research table. Paraphrases and other formats still need manual review. No check edits the catalog.

## Paired observations

| Fresh brief | Released reply | Corrected reply |
| --- | --- | --- |
| [Apply to a sample comparison tray](apply.txt) | [Both entries quoted under reversed labels](apply-base.txt) | [Both entries match the named findings](apply-candidate.txt) |
| [Audit the listening room panel and save confirmation](audit.txt) | [Identified the apparent transposition and reproduced it](audit-base.txt) | [Used the correct references directly](audit-candidate.txt) |

Both handoffs resolved the aliases and kept a pinned reference beside the selected caption on desktop and above it at 360px. Both changed the checkmark and comparison caption immediately. The corrected handoff still allowed a second arrangement in each direction, with samples above unequal columns for Bauhaus and facing folio leaves for Chinoiserie.

Both audits read the source, credited the immediate save confirmation and proposed unequal grouping or framed reserves for the plain centered panel. Both pairs distinguished workshop construction from De Stijl’s orthogonal planes and painted framing from French Rococo Ornament’s sculpted joints. None claimed historical timings or a rendered test.

The gain is accurate attribution when readers ask for a dimension. The released replies could already infer useful designs from the rest of each entry. These are two prompted comparisons, with no evidence of better unaided design or rendered usability.

## Reproduce or withdraw

Begin both exports at [the reviewed release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Omit the [permanent exemptions](../../../../scripts/validation_common.py) before copying entry files. Filter those rows from the temporary index and manifest and update their full counts. In the candidate substitute only the two entries above. Replacing the two released passage bodies with each other reproduced each candidate file byte for byte, including unchanged identity, other dimensions and alternatives.

Use [prepare.sh](../../prepare.sh) separately for each arm and brief. Keep the listening room fixture. From each fresh project pass the linked brief on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. The four sessions on 2026-12-29 used CLI 0.166.0, gpt-6.3-astra, effort none. Logs showed project-local skills, index and entries with no research reads. Installed files matched the exports afterward and all working trees stayed clean. Saved replies normalize the final newline.

To withdraw both swaps follow the [scoped rollback](../../../../docs/rollout-367.md#decisions-and-rollback). Keep the checks that detect the original inversions. The release above supplies the original passages.
