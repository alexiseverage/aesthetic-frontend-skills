# Color and context in three lifestyle profiles (#303)

Start at `2f58ce7b82472eeefe834b1981076888c73a3020`. Revert the #303
review commit to withdraw the three syntheses, dispositions and reader
checks together. The installed entries and lookup data are independent.

## Decisions on 2026-12-29

Each July table had context links but no named sample of inspected works
with trait counts. Withdraw the bands in all three cases. Each reader now
meets a comparison and its limits before the November study. The July
notes remain under Research History with links to corrections.

| Profile | Why revise the lead | What would reopen the question |
|---|---|---|
| [Balletcore](../knowledge/aesthetics/balletcore.md) | Compare the ribs on the Capezio and Bloch wraps with the loose grey Storm jumper. The dancers explain practical layering. The 2022 fashion name follows earlier borrowings. | Seek self-identified outfits and documented changes of studio dress. Retail stills leave movement open. |
| [Barbiecore](../knowledge/aesthetics/barbiecore.md) | The chalet window and the high hem direct attention to details. Best describes the boots as the focus. The film doll carries a lighter check. | Compare independent styling outside product promotion. Verify separate permissions for any reproduction. |
| [Coastal Grandmother](../knowledge/aesthetics/coastal-grandmother.md) | The filled bowl and rust towel suggest use more directly than the neutral chair. Grimes reports Nicoleta’s account and Scharkey interviews a retail executive. | Seek homes and hosts beyond upscale retail. An original dated post could refine the timeline. |

## Reconciliation

Reopened nine complete publisher stills, three per profile, at the linked
source resolutions. The v1 records identify each view and handling decision.
No images were retained or added to the November samples. No thumbnails,
videos, generated assets or uninspected media entered the counts.

Checked the November Markdown records with the media auditor, grouping
each fresh view with its original. This verifies consistency of the listed
works. The earlier exclusions remain as recorded.

- Balletcore lists 31 garments across Capezio (11), Bloch (14) and
  RubiaWear (6). BA26 and BA30 were excluded from 33 inspections.
- Barbiecore lists 35 designs across Mattel shops (14 and 20) and one
  Design Museum installation. November records six additional versions
  and two boundary cases among 43 inspections. The 35 rows alone cannot
  reconstruct all six duplicate pairings.
- Coastal Grandmother lists 32 records. Group the gingham mitt with the
  washed linen mitt for 31 works from Jenni Kayne (12), Rough Linen (10)
  and Farmhouse Pottery (9).

## Verification

Each reader test failed before its profile changed and passed afterward.
Use `python3 -m pytest tests/test_lifestyle_synthesis.py` and run
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
with the three linked paths. Check the committed editorial inventory for
three documented limitations. Run the repository checks and local skill
discovery on the integrated batch.

Follow the [pilot comparison](current-synthesis-301.md#checks) with separate
exports and `tests/workflow-pilot/prepare.sh` installations for the start
and review revisions. Restrict entries, ordered manifest records and index
rows to these three eligible slugs before comparison. The three installed
files, records and rows matched with zero word change. This checks content
and lookup only.
