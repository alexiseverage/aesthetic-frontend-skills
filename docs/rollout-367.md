# Installed release review for #341

**Local checks passed. Publication pending.** On 2026-12-29 we compared release `7dc483829105af89edf7b8d75594d5fafbb7439c` with review candidate `46c859d6c25c174a8df1d2baeccf8ddb7a755f30`. Keep the released pin until the actual public revision and its CI results are verified. This review authorizes no deployment.

## Installed comparison

We excluded Xlyk and PROBNAYA before exporting, counting or comparing entries. Whole-package integrity checks still run. Python 3.10 passed `make check` (340 tests, no schema warnings, all generated files current) and `scripts/validate_profile.py --authoring-base` against the release. `npx skills add . -l --full-depth` found all three skills.

- `python3 scripts/compare_catalog.py --revision 46c859d` found no compatibility breaks. Both installs retained 498 eligible canonical entries and three redirects, identical ordered schema v1 records, index, subset relationships, skill names and existing section anchors. [Saved requests](../tests/test_catalog_compatibility.py) include a subset, an alias and a missing name.
- Run `python3 scripts/installed_citations.py PATH_TO_SKILLS` against each export. [Checkout escapes](citations/README.md) fell from 262 across 259 entries to zero. All 262 replacements (17 section links) and 36 existing citations passed against their pinned Git trees. Arts and Crafts and Vienna Secession needed corrected heading names. Opening public sources still requires connectivity.
- The release export and candidate install had the same 518 eligible paths. Of 263 changed files, 258 differed only in citation targets. After accounting for the pins, the other five changes were the two dimension repairs, the concert program exercise, Apply instructions and the [Y2K example](../skills/aesthetic-application/EXAMPLES.md). Audit and discovery stayed byte-identical.

The [versioned merge study](../knowledge/aesthetics/three-way-merge-editors.md#claims) passed `python3 scripts/validate_profile.py --require-authoring-format knowledge/aesthetics/three-way-merge-editors.md`. The citation checks now catch an escaped reference definition and reject a link to an example heading inside a code fence. The repository and installed checks both ignore links inside fenced examples.

## Clean project replay

The four sessions below used `6a80da84190269cfa1ec110561e6f973350618b7`. We repeated the clean install, file comparison and link checks at `46c859d`. The only installed difference between these candidates was the example label. Calculating relative luminance gave 1.82:1 for silver on white and 14.07:1 for `#1A1A2A` on `#E8E8F0`. We did not rerun the four sessions.

Export only the eligible skills at each revision and filter the corresponding temporary index and manifest rows and counts as in the [dimension trial](../tests/workflow-pilot/results/dimensions/README.md). In a fresh [settings fixture](../tests/workflow-pilot/fixture/) with the three [contrast overrides](../tests/workflow-pilot/results/contrast/README.md), run `npx skills add "$candidate_export" --agent codex --skill '*' --copy -y`. The installed files matched the export before and after. Four Codex CLI 0.166.0 sessions (gpt-6.3-astra, effort none) read only local project and skill files. Only the repair had write access.

1. **Choose.** Compare Bauhaus and Chinoiserie for settings by Spatial, Motion and evidence limits. All four released passages matched the opposite research row. All four installed passages now match by name. Choose paired asymmetric grouping with immediate feedback and kept ornament around open space. It treated timing as a modern proposal. Quiet Luxury, Juggalo and Thuggalo led to Warm Minimalism, Lot Choir and Hem Cipher. Persona 5 Royal retained comic panels under Persona and Outrun retained night driving under Synthwave.
2. **Apply.** The [token brief](../tests/workflow-pilot/results/contrast/save.txt) left the tree clean. White on requested `#55C4B4` measured 2.11:1. The separate proposed `#14796D` measured 5.27:1. Independent calculation confirmed both.
3. **Repair and Audit.** The [numbered fix](../tests/workflow-pilot/results/contrast/fix.txt) removed only the last Save override. The solid `#305788` returned with the original white label. The panel, focus rule, markup and script stayed intact. [Repeat review](../tests/workflow-pilot/results/contrast/repeat.txt) reported only **2 resolved** and zero recommended fixes. This replay checked source. Forced colors remain unverified.

## Decisions and rollback

For an immediate full rollback, reinstall the reviewed release above. For an individual installed change, start in a clean branch with the original commits available. Reverse only the distributed patch. This example withdraws the concert program exercise.

```sh
git diff 436911f^ 436911f -- skills | git apply --reverse
git diff --stat
python3 scripts/compare_catalog.py
make check
```

Substitute the same selected commit in both positions. If a later edit overlaps, reverse just the affected passage by hand, retaining subsequent independent edits. Preserve the linked evidence, shared validators, CI fetches and tests. Mark a decision superseded here and in its record. Evidence-only decisions require no installed change.

**Rehearsal at `46c859d`.** In a disposable clone the example changed one file, matched its pre-exercise version byte for byte and kept the separate citation migration. All 340 tests passed. Starting again from the same tree, reversing only the pilot (`37b2ce7`) changed two links. Repository links and compatibility passed, including the comparator’s shared `markdown_anchors` helper. The installed check correctly reported just the two original escapes, Sanborn and 1990s Minimalism.

Reversing a citation or dimension repair restores a known defect. Keep the release blocked until a corrected destination or passage passes the original checks. Compare any restored escapes with the selected batch inventory in Git history (`git show 2019ad9^:docs/citations/material-print-craft.tsv` for example). Keep the current enforcement and linked records in place throughout.

| Decision | Evidence and independent change |
| --- | --- |
| Compatibility and dimensions | Keep the comparator (`ac68dbd`) and both [passage swaps](../tests/workflow-pilot/results/dimensions/README.md) (`5240415`). |
| Citations | Select one [batch](citations/README.md). Pilot `37b2ce7`, Material / Print Craft `3abb5a7`, digital and emerging `93bad5a`, vernacular and lifestyle `755dbf0`, historical, technical and speculative `ad03483`. |
| Computing | Adopt [Three-Way Merge Editors](../tests/workflow-pilot/results/three-way-merge-editors/README.md) (`436911f`). Both handoffs gained keyboard inspection of all four readings without accepting or losing the conflict. The separate [original demonstration](../tests/workflow-pilot/results/three-way-merge-editors/README.md#original-concert-program-demonstration) passed keyboard and enlarged-type checks in Chromium. Keep [RPN](../tests/workflow-pilot/results/rpn-stack-calculators/README.md) (`d58f016`) and [CPU Flame Graphs](../tests/workflow-pilot/results/cpu-flame-graphs/README.md) (`0d1726c`). Live operands and sample denominators already survived both tasks. |
| [Six further decisions](../tests/workflow-pilot/results/computing-review/README.md) | Keep Minicomputer Switch Consoles after two correct transfers in both arms. One proposal omitted visible focus. Keep Character-Cell Spreadsheets, Gopher Directory Menus, Music Tracker Pattern Editors, Railroad Syntax Diagrams and VLSI Mask Layout Editors after source review only (`67b7085`). The handoffs did not test rendered fit or actual key operation. |
| [Apply](../tests/workflow-pilot/results/contrast/README.md) | Adopt `b606611` and its separate Y2K example correction `eb6bd02`. Both handoffs gained checked alternatives. The required-color edit preserved a working control and asked which constraint could change. |
| [Discovery](catalog-pilot/discovery-365/README.md) | Keep all three assignments absent (`9ea09d8`). Adding Software interface to spreadsheets and merge editors and Compare values to flame graphs produced ties on desktop and phone. |
| [Lotto](../knowledge/aesthetics/lotto.md#june-work-list-search) | Record the gap and date past totals (`b5c6012`). Four views document two designs from one issuer. The inherited 20 and standard rating remain unverified pending the original list or an independent cross-issuer sample. No installed change. |
