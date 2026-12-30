# Standalone research citations

The [reviewed public release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c) is the source for this migration. Xlyk and PROBNAYA remain outside the initiative.

## Final reconciliation #351

At `f732f77`, the five changes below account for all 262 released checkout-only references across 259 entries. No eligible local links escape the installation. No references were added or deleted. The original work and section are preserved except for the two broken heading names corrected in #350. The check reconstructs the inventory directly from the release and compares each entry and destination with its installed counterpart, including repeated links.

| Change | Citations | Entries | Section links |
| --- | ---: | ---: | ---: |
| Pilot #346 | 2 | 2 | 1 |
| [Material / Print Craft #347](material-print-craft.md) | 63 | 63 | 0 |
| Digital and emerging #348 | 56 | 56 | 6 |
| Vernacular and contemporary #349 | 66 | 64 | 3 |
| Historical, technical and speculative #350 | 75 | 74 | 7 |
| Total | 262 | 259 | 17 |

The eleven alias journeys below use only the distributed skills in a fresh project to choose a direction, read application guidance and identify an audit criterion. Opening public citations requires a connection. Separately, validation checks the pinned Git trees for all 262 migrated citations and 36 earlier file links at `c5216be`, including 12 earlier section links. It verifies file and heading existence, without testing network availability or third-party sites.

The original verifier accepted a new checkout-only link in the installed index and a broken heading at the earlier revision. Both now fail. This change removes the temporary inventories and migration command without changing the skills. Use the [scoped rollback](../rollout-367.md#decisions-and-rollback) for any batch below. The previous inventories remain available at `2019ad9^`.

## Release checks

Install the [validation dependencies](../../requirements.txt) with `python3 -m pip install -r requirements.txt`. The validators use `markdown-it-py` to read CommonMark links and tables. Each link a reader can follow counts once, even when several links share a reference definition. Code examples, image sources and unused definitions contribute no citations. Paths in images and reference definitions still have to stay within the installation.

`make check` validates repository links, checks Markdown links within each distributed skill and verifies pinned public file links. It also runs the standalone installation tests. In a shallow checkout, fetch the cited revisions once. The verifier uses the committed files even if local research has changed.

```sh
git fetch --no-tags --depth=1 origin 7dc483829105af89edf7b8d75594d5fafbb7439c
git fetch --no-tags --depth=1 origin c5216bea34aa84bb7ae864aebdcff985cd7b3e26
git fetch --no-tags --depth=1 origin 800565f4c85101e2fc3de12558a278ead9d4244e
git fetch --no-tags --depth=1 origin 9f87ced0569fb17257ca99a0e2a31146b9b50a26
python3 scripts/installed_citations.py
python3 scripts/installed_citations.py /path/to/installed/skills
python3 -m pytest tests/test_installed_citations.py -q
```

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

Only those two link destinations changed in the distributed skills.

## Digital and emerging batch #348

The Digital / Internet-Native and Emerging / Hybrid inventories matched the pilot by entry and exact destination. Each of the 50 digital and six emerging entries had one checkout-dependent citation. All 56 files and six section fragments verified against the released Git tree. This removes exactly 56 exceptions. At the batch starting point `68817e4`, that takes the pending count from 185 to 129.

In a fresh skills-only project, **retrowave** led to Synthwave. Outrun retained its night-driving emphasis, Apply kept copy on stable dark surfaces and Audit could check the coherence of the nostalgic world. **clay UI** led to Claymorphism, with explicit labels and focus rings for Apply and light and dark edge modeling for Audit. Both offline paths worked before and after migration. The optional Direct Media Audit links previously left the installation for missing files. They now open the published sections when connected.

A byte comparison against `68817e4` found only those 56 destination changes in the distributed skills. All 200 related-entry references resolved locally and the installed variant index retained Outrun under Synthwave.

## Historical, technical and speculative batch #350

The pilot inventory matched the installed references by family, entry and destination. This batch moved 75 links in 74 entries from pending to pinned. The family counts were as follows.

| Inventory | Links moved | Entries changed |
| --- | ---: | ---: |
| Historical Design Movements | 38 | 37 |
| Technical / Institutional | 30 | 30 |
| Speculative / Robotics | 7 | 7 |

Atomic Age has two distinct section links. The 1990s Minimalism pilot stayed pinned. Compared with the pilot alone, this leaves 185 pending links in 183 entries, all in other families. A byte comparison against the pilot found only the 75 destination changes in the distributed skills.

The verifier initially rejected two missing headings. The [Arts and Crafts](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/arts-and-crafts.md#direct-visual-research--2026-11-12) and [Vienna Secession](https://github.com/alexiseverage/aesthetic-frontend-skills/blob/7dc483829105af89edf7b8d75594d5fafbb7439c/knowledge/aesthetics/vienna-secession.md#direct-visual-research--2026-11-12) profiles each describe the cited 30 works under “Direct visual research — 2026-11-12”. Only those two destinations use the corrected heading. The historical inventory retains the original `#research-updates--2026-11-12` fragments. All files and headings passed verification against the released Git tree.

In a skills-only project, **William Morris style** and **Wiener Secession** led to local guidance on visible construction and integrated ornament respectively. **Solari Departure Boards** led to keeping unchanged fields readable and checking the settled state. **Clockwork automatons** led to a reading inside a bezel and a check for legible mechanical assembly. All four offline lookups worked before and after migration. The optional research links left the installation before migration and now point to the published profiles. Reading those profiles still requires a connection.

The pilot baseline is `ae26d1d`.

## Vernacular / Commercial and Contemporary Lifestyle batch #349

Both inventories matched the pilot by family, entry and exact destination. Vernacular / Commercial had 48 links in 47 entries and Contemporary Lifestyle had 18 links in 17 entries. Infomercial Offer Screens and Maximalism each cite both a profile and a specific section. All 66 destinations passed verification at the cited release, including those two sections and Barbiecore's Direct Media Audit. The migration retired exactly 66 exceptions and left both families with zero pending links.

In a fresh skills-only installation, **DRTV offer screens** led to Infomercial Offer Screens. Apply describes updating the contents and total together. Audit checks for a stable action strip. **Decorative abundance** led to Maximalism, where Apply starts with a clear user path and Audit checks how hierarchy, rhythm and story organize the layers. Both journeys worked offline before and after migration. The optional links previously left the installation and now open the published Live Home Shopping Graphics and Eclectic Fashion-House Maximalism sections when connected.

A byte comparison with `68817e4` found only the 66 destination changes in the distributed skills.
