# How ornament meets a frame (#311)

Started at `198467fcd301bf10eb29735bf197a4fa17e22ed2` and integrated through
`753f421`. Revert the #311 review commit to withdraw these four profiles,
decisions and reader checks together.

## Decisions on 2026-12-29

Revise all four openings and retain four documented limitations. Each
July study had zero inspected works and no trait counts. Withdraw its
percentage bands and keep the table in dated history with a link to the
correction. Each November study counts 30 works without measuring those
frequencies. The stills leave historical timing open.

| Profile | Reason for revision | When to reopen |
|---|---|---|
| [Art Deco](../knowledge/aesthetics/art-deco.md) | A leaf pair orders a dress repeat in three colorways. The outline of Frankl’s painted shelves builds a skyline. The V&A distinguishes the 1925 exhibition from later naming. | Seek local accounts of buildings and interiors beyond the European and US concentration. |
| [Art Nouveau](../knowledge/aesthetics/art-nouveau.md) | The cloak holds Bruant’s name, Majorelle’s frame meets the shelf and Hoffmann’s basket leaves room around the bowl. The last uses straight lines. | Seek Iberian Modernisme, Italian Stile Liberty and complete rooms. The V&A supplies 20 of 30 objects. |
| [Arts and Crafts](../knowledge/aesthetics/arts-and-crafts.md) | Compare a pierced panel with a printed trellis and a plain chair back. Crane’s ticket leaves a blank for writing. The V&A identifies process engraving where November inferred a woodcut. | Seek workshops beyond the British Morris circle. The gallery qualifies Webb’s chair attribution and dates the range only. |
| [Vienna Secession](../knowledge/aesthetics/vienna-secession.md) | Roller’s S strokes and Olbrich’s entrance concentrate detail against open fields. Distinguish the poster’s 1902 print date from the 1903 exhibition and the association from the workshop. | Seek other exhibitors and period building records. Of 30 credits, 27 involve Hoffmann, Moser or his school, including attributions. |

## Media reconciliation

Reopened 12 complete still views of 11 works. View records give source
dimensions and handling. The two V&A renditions of the basket share
accession M.40-1972 (AN07 and vs-10). A second overlap, the Jettmar
poster E.285-1982 (AN06 and vs-02), was checked by [museum record](https://api.vam.ac.uk/v2/museumobject/O88392)
only. Keep the studies separate. No new works, retained reproductions,
generated assets or thumbnail evidence.

Ran the media auditor against the November Markdown records before and
after grouping each revisit with its work. Counts held. For records
without image URLs, used the linked object page or matched the gallery
caption to the current image. This checks recorded identities and source
distribution. It cannot recover the private file hashes.

- Art Deco retains 15 V&A, 13 Chicago and two Cleveland works. Exclude
  AD09, AD17 and AD18 from the 33 records.
- Art Nouveau retains 20 V&A, four Chicago and six Cleveland works.
  The cabinet and its two details count once.
- Arts and Crafts retains 16 V&A, ten Chicago and four William Morris
  Gallery works. November excluded a tapestry detail from 31 inspections.
- Vienna Secession retains 16 V&A, eight Chicago, five MAK and one
  Secession record. November excluded an 1895 precursor from 31
  inspections. Only the white chair counts in vs-12.

## Verification

Each reader check failed before its revision and passed afterward.
Run `python3 -m pytest tests/test_ornament_synthesis.py` and strict
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the four profiles. Check the editorial inventory, generated files,
repository suite and local skill discovery on the integrated batch.

Repeat the [isolated comparison](current-synthesis-301.md#checks) for
the start and review commits, restricting each Literacy export to the
four eligible slugs above. The four installed files, ordered manifest
records and index rows matched with zero word change. This checks
content and lookup only.
