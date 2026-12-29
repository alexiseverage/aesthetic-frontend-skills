# What carries from buildings, objects and print to a screen (#312)

Started at `7561d49219f4fc42bd08a74877673798be152c96` and integrated
through `72b504f` before committing. Revert the #312 review commit to
withdraw these four profiles, their decisions and the reader checks.

## Decisions on 2026-12-29

Revise all four openings and record four documented limitations. None of
the July text studies identifies an inspected sample with trait counts.
Withdraw each percentage table from current use. The November studies
counted works without coding those rates. Each profile retains the dated
notes and links to its correction.

| Study | Reason to revise | Reopen when |
|---|---|---|
| [Atomic Age](../knowledge/aesthetics/atomic-age.md) | Condell explains the defense commission behind Nitsche’s poster. RCA stages the screen without an atom symbol. The holiday study distinguishes a turning filter from a stand that turns the tree. | Seek household accounts beyond museum staging and continuous playback before specifying operating speed. |
| [Brutalism](../knowledge/aesthetics/brutalism.md) | GSA distinguishes the Weaver frame from its panels. The Chatham survey identifies buff brick and predates the night view. A web directory offers a separate interpretation. | Check alterations after Chatham’s closure, add independent building studies and test web claims on dated sites. |
| [Streamline Moderne](../knowledge/aesthetics/streamline-moderne.md) | Compare the train on a menu with the actual edges of a desk, blender and chair. The V&A specifies vinyl for Weber’s chair. Sutton’s desk colors qualify the photographic estimates. | Seek period finish records for buildings and separate evidence for performance. |
| [Swiss International](../knowledge/aesthetics/swiss-international.md) | Right-aligned role labels meet names inside the Beethoven arcs. The other Tonhalle programme rotates with the bars. Hofmann’s crop provides a different way to group information. | Test reading order beyond the two designers and the poster format, including narrow screens. |

## Reconciliation

Reopened 13 complete stills, fitted to screen. The work records identify
source sizes and credits. The museum catalogue records for the menu and
chair were available through the V&A object API. The Commons originals
replace the smaller November renditions for inspection. No reproductions
retained, generated art, search previews or new works counted. No timed
media examined.

Checked the November Markdown records with the media auditor before and
after grouping the revisits. This checks the recorded identities and
counts. Only the selected views were inspected afresh.

- Atomic Age retains 30 general references including 16 from the V&A,
  plus 32 holiday records including 27 from the Wisconsin Historical
  Society. The 62 include installations counted once each.
- Brutalism retains 28 qualifying Commons photographs. Seven separately
  listed exclusions account for the balance of the 35 inspections.
  The sample remains below the 30-work target.
- Streamline retains 31 of 38 records after six exclusions and grouping
  the two Boysen automobile variants. V&A and Commons supply 12 each.
- Swiss retains 34 of 35 records after excluding the 1950 boundary case.
  NeuGraphic supplies 28, V&A five and AGI one.

## Verification

Each reader test failed on the earlier account and passed after revision.
Run `python3 -m pytest tests/test_modern_movements.py` and
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the four linked profiles. Check the editorial inventory, generated
files, repository suite and skill discovery on the integrated batch.

Repeat the [isolated installation comparison](current-synthesis-301.md#checks)
on the start and review revisions. Restrict both Literacy exports, ordered
manifest entries and index rows to the four eligible slugs before comparing.
Four installed files, four records and four index rows matched with zero
word change. This checks content and lookup only.
