# Reading an image, a control and a moving sequence (#309)

Start at `1c902a0fd4c2556d44bdc82d9427d2ffc3b3d750`. Integrated through
`05c3554` before committing. Revert the #309 review commit to withdraw the
four profiles, dispositions and reader checks together.

## Decisions on 2026-12-29

Revise each lead and keep four documented limitations. The July accounts
collected no image sample. The November studies counted works without
tallying traits. Withdraw all four frequency tables from current use,
preserving them in Research History with links to the corrections.

| Profile | Reason for revision | Reopen when |
|---|---|---|
| [Frutiger Aero](../knowledge/aesthetics/frutiger-aero.md) | Light picks out paper on the calendar and the first box in Songsmith. The archive and publisher show the same window. CARI’s history explains the shared naming credit and 2018 public launch. | Other archives or period playback can test the selection and motion claims. The community site shows recent text reflow only. |
| [Glitch](../knowledge/aesthetics/glitch.md) | Temkin and Menkman describe different transformations. Stearns’s Superfluidity includes a reversal missing from the earlier summary. | Seek independent playable examples of datamoshing. All three counted animations come from Stearns. |
| [Skeuomorphism](../knowledge/aesthetics/skeuomorphism.md) | The archive identifies the IRIX reproduction and acknowledges both calculator contributors. The PNG header resolves the size discrepancy. The Designcember calculator shows a working sum. | Test original software or additional mobile tools before extending response or usability claims beyond the observed tasks. |
| [Synthwave](../knowledge/aesthetics/synthwave.md) | Turbulence carries the Outrun tag. Nocturnal places us behind the glass without a grid. Only the earlier driving trailer samples establish travel. | Seek independent scenes and non-driving playback. Signalnoise supplies 19 of 30 works and White also made Atlas. |

## Media reconciliation

Reopened ten complete still views, including the second Songsmith
rendition. Inspected one native GIF frame by frame and checked its frame
durations. Exercised two live sites in fresh Chromium sessions at
1280×900. The work records give the exact views, credits and handling.
No reference files retained, generated assets or new qualifying works.
The Signalnoise Outrun project and its first image were unavailable
through the web reader. The Outrun comparison uses the artist’s tagged
Turbulence release. The Neon Drive press kit supplies developer context.
No trailer replay or soundtrack assessment in this pass.

Ran the media auditor against the November Markdown records and again
with each revisit grouped under the corresponding original. Preserved
the counts and exclusions. No discovery thumbnails contributed.

- Frutiger Aero retains 33 CARI stills from 38 records. Exclude the
  type specimen, unresolved FA25 and three revival sites.
- Glitch retains 27 stills and three animations from 35 records. Two
  installation arrangements, a repeated Circles view, an Elegy title
  treatment and the Chrome comparison stay outside the count.
- Skeuomorphism retains 30 stills and three browser works from 37 records.
  Exclude SK12, SK13, SK15 and SK17. GUIdebook supplies 16 and two
  audio publishers supply seven each.
- Synthwave retains 27 stills and three trailers from 40 records.
  Keep the ten secondary treatments with their original projects.

## Verification

The four reader checks failed before their respective changes and passed
afterward. Run `python3 -m pytest tests/test_digital_synthesis.py` and
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the four linked profiles. Check the editorial inventory and run
repository checks and local skill discovery on the integrated batch.

Repeat the [isolated comparison](current-synthesis-301.md#checks) for the
start and review revisions. Restrict each Literacy export to the four
eligible entries, their ordered manifest records and their index rows
including Outrun. Four installed files, four records and five rows matched
with zero word change. The [earlier Outrun control](../tests/workflow-pilot/results/response/follow-up/README.md)
exercises the named variant. This comparison checks lookup and content only.
