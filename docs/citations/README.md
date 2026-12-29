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

A missing heading requires an explicit review of the cited section. In particular, the Arts and Crafts and Vienna Secession entries point at `#research-updates--2026-11-12`. Both profiles use “Direct visual research — 2026-11-12” at this revision. Preserve the original references in the inventory when recording any approved correction in the historical batch.
