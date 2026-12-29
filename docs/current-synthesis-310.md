# Reading relief, marks, place and shared work (#310)

Started at `05c3554a4762631344badc66edd5da361bfeca8b`, integrated through
`7561d49`. Revert the #310 review commit to withdraw the profiles,
dispositions and reader checks together.

## Decisions on 2026-12-29

Revise all five openings and record five documented limitations. The July
sources give no named visual sample with trait numerators. Retain their
tables as dated history and withdraw the percentages. The November studies
supply counts of works. Cybersigilism already had a qualitative account
above its July table. It needed a specific comparison and clearer credits.

| Profile | Reason for revision | When to reopen |
|---|---|---|
| [Claymorphism](../knowledge/aesthetics/claymorphism.md) | Milan’s play buttons show where shading gives a face volume. Marcuz keeps that cue against charcoal. Malewicz supplies a formulation and a technique. | Seek working products beyond promotional mockups before extending press or usability claims. |
| [Neumorphism](../knowledge/aesthetics/neumorphism.md) | Giebl reverses the relief. Themesberg keeps the panel raised when a row opens. The proposed selection and focus colors have separate contrast calculations. | Test keyboard use and selection in products. The live checks establish settled states only. |
| [Cybersigilism](../knowledge/aesthetics/cybersigilism.md) | Follow the spaces in the Durbin and Rose uploads and 0p4qu3’s collarbone work. Tattoodo confirms uploaders. Dazed identifies the artist. Interviewees differ on politics and revival. | Seek independent artist, wearer and photographer credits where unresolved and accounts outside the two publishing platforms. |
| [Scandi Noir](../knowledge/aesthetics/scandi-noir.md) | Compare the BFI’s account of daylight in Insomnia with its obstructed interior still. The Trom cover and trailer show different aspects of one investigation. | Seek additional productions and episode sequences beyond distributor promotion. The 30-work target remains open. |
| [Solarpunk](../knowledge/aesthetics/solarpunk.md) | Issue 8 credits Ona Abram Gil. The collective’s text explains what its pictured canopy does. Antonelli’s portrait tests what the magazine title alone can support. | Seek independent publishers and community project records. The 30-work target remains open. |

## Media reconciliation

Reopened 11 complete stills fitted to screen, including one excluded
comparison. Exercised two live sites in fresh Chromium sessions at
1400×1000. Removed 11 temporary analytical images and four browser
captures. No new qualifying works, discovery thumbnails, generated art
or retained reproductions. The Trom distributor page confirmed the
trailer link. Playback was unavailable through the web reader. Its two
intervals remain attributed to the November inspection.

Ran the media auditor on the November records and again with each
revisit grouped with its original. Counts matched.

- Claymorphism retains 31 of 39 records after eight exclusions. Thirty
  Dribbble projects include two animations. The remaining work is a live site.
- Neumorphism retains 28 Dribbble stills and three interactive sites from
  33 records. Two neighboring designs stay excluded.
- The [Cybersigilism ledger](../knowledge/media-audits/cybersigilism.json)
  has 59 inspected records. Five repeat views and three comparisons leave
  51 works, 42 from Dazed. Eighteen earlier discovery leads remain outside.
- Scandi Noir has 34 records. Three covers share series with trailers.
  Two exclusions leave 29 works, 27 from MHz Choice.
- Solarpunk has 40 records. Eleven comparisons and one repeated view of
  Hand in Hand leave 28 works, 27 from Solarpunk Magazine.

## Verification

Each reader test failed on the prior account and passed after revision.
Run `python3 -m pytest tests/test_hybrid_synthesis.py` and strict
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the linked profiles. Check the editorial inventory, generated artifacts,
repository suite and local skill discovery on the integrated batch.

Repeat the [isolated comparison](current-synthesis-301.md#checks) on the
start and review revisions, restricting both exports to the five eligible
slugs above before comparison. Five installed entries, five ordered
manifest records and five index rows matched. Installed word change was
zero. This checks content and lookup only.
