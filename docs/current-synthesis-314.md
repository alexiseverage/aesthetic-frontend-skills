# What the surface tells a reader (#314)

Started at `72b504f01ec18421d36f4784e1eea8691d8884c1` and integrated
through `e85806b`. Revert the #314 review commit to withdraw these three
profiles, their decisions and reader checks together.

## Decisions on 2026-12-29

Revise all three openings. Retain three documented limitations. The July
fashion and type accounts used text alone. The July tea brief listed four
sources and six thematic clusters. None supplies a sample of inspected
works with trait counts. Withdraw each set of percentages, keep it in
dated history and link to the correction. The November studies count
works without measuring those rates.

| Profile | What changes the reading | When to reopen |
|---|---|---|
| [1990s Minimalism](../knowledge/aesthetics/1990s-minimalism.md) | The back view resolves one strap meeting a rising edge. Klein’s dress and Lang’s boot both isolate a detail. Sander’s red-orange field and Pawson’s warm stone keep that restraint. | Seek complete campaign layouts, packaging and more labels before inferring a type system. |
| [New Wave Typography](../knowledge/aesthetics/new-wave-typography.md) | Compare letterpress joins, offset script and the receding title of *Pacific Wave*. Hofmann already used a diagonal. Weingart distinguishes the American labels from what he taught. | Seek early published uses of the names and more Cranbrook work. The 31 records include predecessors and restrained commissions. |
| [Wabi-Sabi / Slow Living](../knowledge/aesthetics/wabi-sabi-slow-living.md) | The jar’s rim still holds a lid. Compare the Mount Fuji design with the mended Korean bowl. A retailer’s advice about tableware carries a different claim from a host’s selection for a gathering. | Seek treatment records for the seams, documented interiors and lettering for gatherings, and continuous footage for movement. |

## Media reconciliation

Reopened 11 complete stills, four each for fashion and typography and
three for the vessel comparison. The records give the delivered pixel
dimensions. Images were streamed for study, with larger views fitted to
screen. No new works, retained reproductions, generated examples or
thumbnail evidence. Context texts contribute no images.

The media auditor reproduced the November Markdown counts before and
after grouping revisits with the original IDs. This checks the recorded
identities and distributions. It cannot recover private hashes or prove
inspection of the other images.

- Fashion retains 31 works and projects from 36 records. Group mn-06
  and mn-07 with mn-08, mn-12 and mn-14 with mn-11 and mn-15 with mn-16.
  The V&A supplies 13 works and MAK ten. Pawson’s new address for
  Eberle’s interior remains part of mn-35.
- Type retains 31 prints or objects, including nw-24 as a predecessor.
  Chicago supplies 16. The three Cooper Hewitt prints have separate
  accessions on one page.
- Tea retains 26 Chicago and four Cleveland works after excluding WS19,
  WS23 and WS30–WS34 from 37. The new view of WS31 remains excluded.

## Verification

The reader checks failed on the original profiles and passed after the
revisions. Ran `python3 -m pytest tests/test_type_and_restraint_synthesis.py`
and strict `scripts/validate_profile.py --schema-mode strict --require-authoring-format`
on all three profiles. Run the inventory, generated checks, full suite
and skills discovery with the integrated batch.

Repeated the [isolated comparison](current-synthesis-301.md#checks) for
the start and staged revision. Restricted each export to the three slugs
above. The installed files, ordered manifest records and index rows
matched. Word counts held at 864, 876 and 944 respectively. This checks
installed content and lookup, with no change to application guidance.
