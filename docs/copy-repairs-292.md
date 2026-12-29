# Remaining copy repairs (#292)

Start at `178e294792a5652e7d8c582e58ca81215edda882`. The saved diff is
`git show 506ef68e679aacf37fbf6d8cfe5aeb7c7715b6b7`. Revert that commit to
withdraw these five edits independently of [the first pair](copy-repairs-291.md).

## Reconciliation

Run `python3 scripts/research_inventory.py --editorial --revision REV` from
the repair checkout for each revision. These are advisory findings.

| Revision | Malformed dimensions | Duplicate comparisons | CSS insertions | Broken punctuation |
| --- | ---: | ---: | ---: | ---: |
| Reviewed `1d0000a` | 42 | 7 | 7 | 7 |
| After #291, at `178e294` | 35 | 5 | 5 | 5 |
| After #292, at `506ef68` | 0 | 0 | 0 | 0 |

Cassette Futurism accounted for one comparison, CSS insertion and punctuation
error. Space Western had those three plus seven dimension insertions. Both
installed files stayed unchanged in #292. Each of the five below had the
same ten findings as Space Western. Their files, sections and flagged excerpts
still matched the reviewed revision when this repair began.

## Standalone reading check

For each side, export only `skills/aesthetic-literacy` with `git archive`,
then run `sh tests/workflow-pilot/prepare.sh EXPORT NEW_PROJECT` separately.
Follow each installed index row to its entry. The index rows, manifest records
and frontmatter matched, including canonical names, three aliases per entry
and the `standard` evidence level. Word counts include frontmatter.

| Entry | Words before → after | What survives the repair |
| --- | ---: | --- |
| Chibi Mecha | 1,036 → 801 | Oversized heads and compressed bodies still distinguish the proportions from realistic mecha. Giant eyes or cameras and snap-to-pose motion remain. |
| Kawaii / Cute-Tech | 1,030 → 802 | The soft materials include both plush and vinyl. The comparison keeps the narrower relationship role of Companion-Bot. |
| Nanopunk | 1,016 → 781 | The comparison keeps microscopic swarms and programmable matter. The layout sentence keeps ambiguous scale alongside whitespace and hierarchy. |
| Post-apocalyptic / Scavenged Tech | 1,022 → 784 | Mismatched paint, bolt-on modules and patch welding remain. The comparison still limits the Solarpunk overlap to repair and reuse. |
| Uncanny Android / Humanoid Realism | 1,040 → 807 | The near-human silhouette still reveals selected mechanics. Gaze lock, humanlike pauses and the contrast with stylized companions remain. |

All 35 dimension descriptions retain their wording. The readability and
borrowing advice appears once per entry. Each UI passage separates palette,
type and texture. Each CSS color rule still reserves variants for depth or
emphasis. Stable accessible surfaces, solid panels and reduced-motion
alternatives remain in each standalone file.

The ordinary `make check` passed, including generated artifact checks and
218 tests. Local `skills add . -l --full-depth` found all three skills.

## Open research

Check proportions across Chibi Mecha product lines, face placement at rest
for Cute-Tech and continuous footage versus edits for Uncanny Android.
Investigate visible assembly in Nanopunk and working repairs in Scavenged
Tech. These copy checks establish neither frequency nor observed timing.
