# Reading a border, a frame and a film set (#313)

Started at `753f42145e29b0789374be4c7a35b1bcf235c6cc` and integrated through
`72b504f`. Revert the #313 review commit to withdraw the three profile
changes, review decisions and reader tests together.

## Decisions on 2026-12-29

Revise all three leads and record three documented limitations. The July
tables for Chinoiserie and Gothic Revival each give four sources without
an inspected denominator. Neither November study tallied traits. Withdraw
the bands and link the original tables to the corrections. The August film
brief had no percentages and no inspected sample.

| Profile | Reason for revision | When to reopen |
|---|---|---|
| [Chinoiserie](../knowledge/aesthetics/chinoiserie.md) | The saucer isolates a scene while the cotton joins scenes. Cleveland leaves the painter open. Chicago names a designer, engraver and manufacturer. Keep the histories of export and imitation distinct and include the Met’s feminist critique. | Seek Chinese workshop accounts and later makers outside the British and French collecting emphasis. |
| [Gothic Revival](../knowledge/aesthetics/gothic-revival.md) | The V&A qualifies Wyatt’s role and records renewed upholstery. The Met identifies Greek and Gothic sources in Edward Pugin’s chair. His father’s manufactured plate carries its own moral argument. | Check commission records for the armchair and compare buildings outside the British sample. |
| [German Expressionist Horror](../knowledge/aesthetics/german-expressionist-horror.md) | The photograph shows a bend in a roof. Meyer praises calm distortion. The Marmorhaus poster and Goldwyn ad offer different lettering and the ad uses another critical term. | Seek independent productions and three playable versions from different works with documented restoration histories before generalizing pace. |

## Media reconciliation

Reopened eight complete still images. The records identify the inspected
versions, dimensions, credits and handling. Cleveland and Chicago images
were temporary analytical downloads. No reference files retained, generated
assets, thumbnails or new works added. The Nosferatu restoration description
was reopened. The playback samples remain those of November.

Ran the media auditor on the November records, then grouped each new
inspection with the original work. Counts held.

- Chinoiserie has 32 still works from 33 Markdown records. Exclude the
  silver salver. V&A supplies 18, Chicago six and Cleveland eight.
- Gothic Revival has 40 still works from the 52 inspected records in
  the [ledger](../knowledge/media-audits/gothic-revival.json). Keep four
  duplicates, eight other exclusions and 26 discovery leads outside the
  count. V&A supplies 36, the Met and Strawberry Hill two each.
- German Expressionist Horror has 16 listed works from 28 inspections.
  Audit the 16 linked records, including one playable film. Commons
  supplies 12 and LACMA four. The 12 separate exclusion notes include
  the second Golem poster treatment. They lack complete media locators
  for an independent replay of every exclusion. The mixed sample remains
  below 30 and includes a reconstruction and American comparisons.

## Verification

Each reader test failed before its revision and passed afterward.
Run `python3 -m pytest tests/test_historical_sources.py` and strict
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the three profiles. Check editorial inventory, generated files,
repository tests and skill discovery on the integrated batch.

Repeat the [isolated comparison](current-synthesis-301.md#checks) for
the start and review commits. Restrict both Literacy exports to the
three eligible slugs above. The three installed files, ordered manifest
records and index rows matched with zero word change. This checks only
content and lookup.
