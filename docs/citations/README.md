# Standalone research citations

The [reviewed public release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c) is the source for this migration. The family TSV files preserve each released entry and exact destination, including fragments and repeated references. Only a `pending` row permits the corresponding relative link. A `pinned` row requires the same work at the public commit. Xlyk and PROBNAYA remain outside the initiative.

## Pilot #346

The checkout contains all 262 referenced paths across 259 eligible entries. Copying the distributed skills alone puts all 262 outside the installation. The three additional references belong to Atomic Age, Infomercial Offer Screens and Maximalism. The counts match the review.

| Family | Released links | Released files | Pending links after pilot | Pending files after pilot |
| --- | ---: | ---: | ---: | ---: |
| Material / Print Craft | 64 | 64 | 63 | 63 |
| Historical Design Movements | 39 | 38 | 38 | 37 |
| Digital / Internet-Native | 50 | 50 | 50 | 50 |
| Emerging / Hybrid | 6 | 6 | 6 | 6 |
| Technical / Institutional | 30 | 30 | 30 | 30 |
| Vernacular / Commercial | 48 | 47 | 48 | 47 |
| Speculative / Robotics | 7 | 7 | 7 | 7 |
| Contemporary Lifestyle | 18 | 17 | 18 | 17 |
| Total | 262 | 259 | 260 | 257 |

In a fresh skills-only project, **Sanborn insurance atlas sheets** resolves to Sanborn Fire Insurance Maps. Apply keeps the building tint and adds a separate circle for a selected address. Audit can check for keyed footprints and an address index. The [research profile](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/sanborn-fire-insurance-maps.md) describes the Hillsboro sheet with red pencil circles.

**CK minimalism** resolves to 1990s Minimalism. Apply gives one object room for inspection. Audit can check whether the material and cut still carry the design. The [Direct Media Audit](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/1990s-minimalism.md#direct-media-audit) distinguishes 36 inspected records from 31 qualifying works. Both paths use the installed index and entries offline. Opening the optional provenance links requires a connection.

Only those two link destinations changed in the distributed skills. To roll back, revert the pilot commit together with its inventory and validation changes. Retain the baseline fetch if other checks depend on it.

## Checking and migrating

In a shallow checkout, fetch the cited release once with `git fetch --no-tags --depth=1 origin 7dc483829105af89edf7b8d75594d5fafbb7439c`. The verifier uses that Git tree and its headings, independently of any working-tree research edits.

```sh
python3 scripts/installed_citations.py
python3 scripts/installed_citations.py /path/to/installed/aesthetic-literacy
python3 -m pytest tests/test_installed_citations.py -q
```

For a reviewed batch, run `python3 scripts/installed_citations.py --migrate material-print-craft` from the checkout, substituting one or more family TSV stems. Each batch has its own ledger. The command checks the installed references against the frozen rows, checks the proposed destinations before writing, prints the affected references, and rechecks the result. Inspect the diff, exercise a representative alias and local guidance in each family, and run `make check`. Keep the family files and corresponding entry edits together for rollback.

## Digital and emerging batch #348

The [Digital / Internet-Native](digital-internet-native.tsv) and [Emerging / Hybrid](emerging-hybrid.tsv) inventories matched the pilot by entry and exact destination. Each of the 50 digital and six emerging entries had one checkout-dependent citation. All 56 files and six section fragments verified against the released Git tree. This removes exactly 56 exceptions. At the batch starting point `68817e4`, that takes the pending count from 185 to 129.

In a fresh skills-only project, **retrowave** led to Synthwave. Outrun retained its night-driving emphasis, Apply kept copy on stable dark surfaces and Audit could check the coherence of the nostalgic world. **clay UI** led to Claymorphism, with explicit labels and focus rings for Apply and light and dark edge modeling for Audit. Both offline paths worked before and after migration. The optional Direct Media Audit links previously left the installation for missing files. They now open the published sections when connected.

A byte comparison against `68817e4` found only those 56 destination changes in the distributed skills. All 200 related-entry references resolved locally and the installed variant index retained Outrun under Synthwave. To roll back, revert the #348 commit with its two ledgers, entry edits and reader tests together.

## Historical, technical and speculative batch #350

The pilot inventory matched the installed references by family, entry and destination. This batch moved 75 links in 74 entries from pending to pinned. The exact references are in the following inventories.

| Inventory | Links moved | Entries changed |
| --- | ---: | ---: |
| [Historical Design Movements](historical-design-movements.tsv) | 38 | 37 |
| [Technical / Institutional](technical-institutional.tsv) | 30 | 30 |
| [Speculative / Robotics](speculative-robotics.tsv) | 7 | 7 |

Atomic Age has two distinct section links. The 1990s Minimalism pilot stayed pinned. Compared with the pilot alone, this leaves 185 pending links in 183 entries, all in other families. A byte comparison against the pilot found only the 75 destination changes in the distributed skills.

The verifier initially rejected two missing headings. The [Arts and Crafts](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/arts-and-crafts.md#direct-visual-research--2026-11-12) and [Vienna Secession](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/vienna-secession.md#direct-visual-research--2026-11-12) profiles each describe the cited 30 works under “Direct visual research — 2026-11-12”. Only those two destinations use the corrected heading. The historical inventory retains the original `#research-updates--2026-11-12` fragments. All files and headings passed verification against the released Git tree.

In a skills-only project, **William Morris style** and **Wiener Secession** led to local guidance on visible construction and integrated ornament respectively. **Solari Departure Boards** led to keeping unchanged fields readable and checking the settled state. **Clockwork automatons** led to a reading inside a bezel and a check for legible mechanical assembly. All four offline lookups worked before and after migration. The optional research links left the installation before migration and now point to the published profiles. Reading those profiles still requires a connection.

To roll back this batch, revert the #350 commit, including the three ledgers, two heading corrections and corresponding tests. The pilot baseline is `ae26d1d`.

## Vernacular / Commercial and Contemporary Lifestyle batch #349

Both inventories matched the pilot by family, entry and exact destination. [Vernacular / Commercial](vernacular-commercial.tsv) had 48 links in 47 entries and [Contemporary Lifestyle](contemporary-lifestyle.tsv) had 18 links in 17 entries. Infomercial Offer Screens and Maximalism each cite both a profile and a specific section. All 66 destinations passed verification at the cited release, including those two sections and Barbiecore's Direct Media Audit. The migration retired exactly 66 exceptions and left both families with zero pending links.

In a fresh skills-only installation, **DRTV offer screens** led to Infomercial Offer Screens. Apply describes updating the contents and total together. Audit checks for a stable action strip. **Decorative abundance** led to Maximalism, where Apply starts with a clear user path and Audit checks how hierarchy, rhythm and story organize the layers. Both journeys worked offline before and after migration. The optional links previously left the installation and now open the published Live Home Shopping Graphics and Eclectic Fashion-House Maximalism sections when connected.

A byte comparison with `68817e4` found only the 66 destination changes in the distributed skills. To roll back, revert the #349 commit with its two inventories, entry edits and reader tests together.
