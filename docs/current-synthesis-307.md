# Reading claims, performance and place in internet imagery (#307)

Start at `ca0ec1c3ca9e06fd9fed077809e7e87d8c80702e`. Integrated through
`5e5601c` before committing. Revert the #307 review commit to withdraw
these profiles, dispositions and reader checks together.

## Decisions on 2026-12-29

Revise all three leads and record a documented limitation for each. The
July bands lack a named visual sample and trait counts. The Clowncore
links include tags and boards. The other two packets contain placeholder
references. Keep them under Research History with dated corrections.
Use the located November records for work counts only.

| Profile | What changes for the reader | When to reopen |
|---|---|---|
| [AI Slop / Synthetic Corporate Art](../knowledge/aesthetics/ai-slop-synthetic-corporate-art.md) | Follow a craft claim through a repost and compare the tunnel illustration with the ticket promise. BUCK’s project account supplies Alegria’s credits and chronology. Herrera’s own link returned 404. | Twelve Faithful posts dominate 18 projects. Seek independent corporate production records and playable examples. The 30-work target remains open. |
| [Clowncore](../knowledge/aesthetics/clowncore.md) | Compare Kamran’s painted expression, Camposarcone’s collar and Loftis’s interpretation of Pierrot. The interviewees explain their own practice. Spangenberg photographed the editorial. | Dazed supplied 24 of 30 works. Seek performances and accounts beyond these publishers. Photographer credits for the two personal looks remain open. |
| [Dreamcore / Weirdcore](../knowledge/aesthetics/dreamcore-weirdcore.md) | Compare Wang’s pool with Yunbomu’s bowl. Moore supplies the Weirdcore label. Withdraw the earlier material identification and keep the second view of Wang’s mushroom sculpture with the first. | Seek dated community sources beyond the three creators. Confirm the bowl material and bedroom title with the artists. |

## Evidence checks

Reopened 11 complete still views at the linked publisher renditions,
fitted to screen. No reference files retained, generated assets, new
qualifying works or timed observations. The v1 records give locators,
attributions and handling. The media auditor returned the same totals
before and after grouping the revisits with their originals.

- AI Slop has four HKS records, 13 from 404 Media and one campaign
  from FakeBelieve. The three revisits cover two posts and the campaign.
- Clowncore has 24 Dazed, five Input and one Sartorial record. Revisited
  one from each. The two Markdown lists support qualifying counts.
  They cannot independently reconstruct all prior duplicate pairings
  or discovery exclusions.
- Dreamcore / Weirdcore has 38 [ledger records](../knowledge/media-audits/dreamcore-weirdcore.json).
  Three duplicate views and three exclusions leave 32 works. The five
  revisits cover four works. YY-Exhibit2 shows YY-Yesterday from another
  angle. YY-Exhibit shows the bedroom.

## Verification

Each reader check failed before its profile changed and passed afterward.
Run `python3 -m pytest tests/test_internet_synthesis.py` and strict
`scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on the three paths. Check the editorial inventory at the review revision
and run repository checks and local skill discovery on the integrated batch.

Follow the [isolated comparison](current-synthesis-301.md#checks) on the
start and review revisions. Restrict the exports, ordered manifest entries
and index rows to the three eligible slugs before comparison. The installed
files, records and rows matched with zero word change. This verifies
content and lookup only.
