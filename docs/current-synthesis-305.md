# Study, equipment and accumulation in three lifestyle profiles (#305)

Started at `efc951cd75469003998ce809a36adabc38d84f7f` and integrated through
`d6a2ab6` before committing. Revert the #305 review commit to withdraw these
three profiles, their decisions and reader tests together.

## Decisions on 2026-12-29

Each July table described frequencies without an inspected sample or trait
counts. The November studies counted works and did not measure those rates.
Withdraw the bands, preserve the tables under Research History and link
each to its correction. Keep three documented limitations.

| Profile | What the reader can now distinguish | What would reopen the question |
|---|---|---|
| [Dark Academia](../knowledge/aesthetics/dark-academia.md) | Setting poems side by side and sharing reading lists give study a visible form. The one explicitly named example shows architecture against blue sky. It provides no evidence for typography. | Seek dated works from several communities. The 13 Commons records leave a gap to the working target of 30. |
| [Gorpcore](../knowledge/aesthetics/gorpcore.md) | A two-tone leg comes off. A navy shell opens at the pockets. Chen sees outdoor equipment in the city and Jones takes it back to the trail. | Compare wearer accounts and outfits across cities and periods. Two makers supplied 31 of the 32 items. |
| [Maximalism](../knowledge/aesthetics/maximalism.md) | A repeated band links the jacket to the map skirt. Gathered edges organize the gold dress. Twisted cord separates two floral scales. | Look beyond Michele’s Gucci before generalizing to other periods, interiors and collectors. One 2017 collection supplies 22 of 30 works. |

## Media reconciliation

Reopened seven complete stills, two for each of the first two profiles
and three for Maximalism. Dimensions in the records describe the source
renditions. Each new inspection belongs to its existing work. The Commons
exterior is the 4032×3024 original and the chair is the publisher’s
1600×812 opening view. The larger chair file, the porcelain image and
a Rover pack view were unavailable or incomplete in this pass. No new
observations rely on those attempts. No reference files retained, no
thumbnails or generated work counted and no behavior timed.

Checked the November Markdown records with the media auditor before and
after grouping the reopened views. Counts and source distributions held.

- Dark Academia lists 13 qualifying stills. Five exclusions account for
  the remainder of November’s 18 inspections. The six discovery records
  remain outside the count.
- Gorpcore lists 14 Topo Designs, 17 Cotopaxi and one Arc’teryx design.
  These include the original study’s equipment boundary comparisons.
- Maximalism lists 47 views. Seven exclusions and ten grouped views leave
  seven Gucci, 22 ELLE and one British Vogue record. Group décor 2 and
  3 with 1, each 2018 and 2019 campaign with its own opening view, and
  look 70 with 30 under the original conservative skirt comparison.

## Verification

Each reader test failed before its profile changed and passed afterward.
Run `python3 -m pytest tests/test_lifestyle_practices.py` and strict
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the three paths. Check the committed editorial inventory for the
three decisions. Run repository checks and skill discovery on the
integrated batch.

Repeat the [isolated comparison](current-synthesis-301.md#checks) on the
start and review revisions. Limit both Literacy exports, ordered manifest
entries and index rows to the three eligible slugs above before comparison.
The installed files, records and rows matched with zero word change. This
checks content and lookup only.
