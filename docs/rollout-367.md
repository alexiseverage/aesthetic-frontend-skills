# Installed release review for #341

**Local checks passed. Publication pending.** On 2026-12-29 we compared release `7dc483829105af89edf7b8d75594d5fafbb7439c` with integrated candidate `6a80da84190269cfa1ec110561e6f973350618b7`. Keep the released pin until the actual public revision and its CI results are verified. This review authorizes no deployment.

## Installed comparison

We excluded Xlyk and PROBNAYA before exporting, counting or comparing entries. Whole-package integrity checks still run. Python 3.10 passed `make check` (337 tests, no schema warnings, all generated files current) and `scripts/validate_profile.py --authoring-base` against the release. `npx skills add . -l --full-depth` found all three skills.

- `python3 scripts/compare_catalog.py --revision 6a80da8` found no compatibility breaks. Both installs retained 498 eligible canonical entries and three redirects, identical ordered schema v1 records, index, subset relationships, skill names and existing section anchors. [Saved requests](../tests/test_catalog_compatibility.py) include a subset, an alias and a missing name.
- Run `python3 scripts/installed_citations.py PATH_TO_SKILLS` against each export. [Checkout escapes](citations/README.md) fell from 262 across 259 entries to zero. All 262 replacements (17 section links) and 36 existing citations passed against their pinned Git trees. Arts and Crafts and Vienna Secession needed corrected heading names. Opening public sources still requires connectivity.
- The release export and candidate install had the same 518 eligible paths. Of 262 changed files, 258 differed only in citation targets. After accounting for the pins, the four remaining files matched the reviewed changes below, including the new citation in Three-Way Merge Editors. Audit and discovery stayed byte-identical.

## Clean project replay

Export only the eligible skills at each revision and filter the corresponding temporary index and manifest rows and counts as in the [dimension trial](../tests/workflow-pilot/results/dimensions/README.md). In a fresh [settings fixture](../tests/workflow-pilot/fixture/) with the three [contrast overrides](../tests/workflow-pilot/results/contrast/README.md), run `npx skills add "$candidate_export" --agent codex --skill '*' --copy -y`. The installed files matched the export before and after. Four Codex CLI 0.166.0 sessions (gpt-6.3-astra, effort none) read only local project and skill files. Only the repair had write access.

1. **Choose.** Compare Bauhaus and Chinoiserie for settings by Spatial, Motion and evidence limits. All four released passages matched the opposite research row. All four installed passages now match by name. Choose paired asymmetric grouping with immediate feedback and kept ornament around open space. It treated timing as a modern proposal. Quiet Luxury, Juggalo and Thuggalo led to Warm Minimalism, Lot Choir and Hem Cipher. Persona 5 Royal retained comic panels under Persona and Outrun retained night driving under Synthwave.
2. **Apply.** The [token brief](../tests/workflow-pilot/results/contrast/save.txt) left the tree clean. White on requested `#55C4B4` measured 2.11:1. The separate proposed `#14796D` measured 5.27:1. Independent calculation confirmed both.
3. **Repair and Audit.** The [numbered fix](../tests/workflow-pilot/results/contrast/fix.txt) removed only the last Save override. The solid `#305788` returned with the original white label. The panel, focus rule, markup and script stayed intact. [Repeat review](../tests/workflow-pilot/results/contrast/repeat.txt) reported only **2 resolved** and zero recommended fixes. This replay checked source. Forced colors remain unverified.

## Decisions and rollback

To withdraw a change, revert the indicated commit with its tests and evidence, then rerun the checks. For a complete rollback reinstall the release above.

| Decision | Evidence and independent change |
| --- | --- |
| Compatibility and dimensions | Keep the comparator (`ac68dbd`) and both [passage swaps](../tests/workflow-pilot/results/dimensions/README.md) (`5240415`). |
| Citations | Restore the migration inventories by reverting enforcement `2019ad9` first. Then revert the affected [batch](citations/README.md) with its inventory and tests. Material / Print Craft `3abb5a7`, digital and emerging `93bad5a`, vernacular and lifestyle `755dbf0`, historical, technical and speculative `ad03483`. Withdraw the pilot `37b2ce7` last. Preserve the release fetch for compatibility checks. |
| Computing | Adopt [Three-Way Merge Editors](../tests/workflow-pilot/results/three-way-merge-editors/README.md) (`436911f`). Both handoffs gained keyboard inspection of all four readings without accepting or losing the conflict. Keep [RPN](../tests/workflow-pilot/results/rpn-stack-calculators/README.md) (`d58f016`) and [CPU Flame Graphs](../tests/workflow-pilot/results/cpu-flame-graphs/README.md) (`0d1726c`). Live operands and sample denominators already survived both tasks. |
| [Six further decisions](../tests/workflow-pilot/results/computing-review/README.md) | Keep Minicomputer Switch Consoles after two correct transfers in both arms. One proposal omitted visible focus. Keep Character-Cell Spreadsheets, Gopher Directory Menus, Music Tracker Pattern Editors, Railroad Syntax Diagrams and VLSI Mask Layout Editors after source review only (`67b7085`). The handoffs did not test rendered fit or actual key operation. |
| [Apply](../tests/workflow-pilot/results/contrast/README.md) | Adopt `b606611`. Both handoffs gained checked alternatives. The required-color edit preserved a working control and asked which constraint could change. |
| [Discovery](catalog-pilot/discovery-365/README.md) | Keep all three assignments absent (`9ea09d8`). Adding Software interface to spreadsheets and merge editors and Compare values to flame graphs produced ties on desktop and phone. |
| [Lotto](../knowledge/aesthetics/lotto.md#june-work-list-search) | Record the gap and date past totals (`b5c6012`). Four views document two designs from one issuer. The inherited 20 and standard rating remain unverified pending the original list or an independent cross-issuer sample. No installed change. |
