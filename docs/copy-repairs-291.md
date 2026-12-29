# First copy repair (#291)

The comparison starts at `b901257b2584ace93d3ac5246cf56e91b393321e`.
The saved patch is `git show 59fc0e7816e7c629a7df089b36866da701ecc7ab`.
Revert that single commit to withdraw the repair. Both installed files at
the start still matched the reviewed revision `1d0000a`.

For each revision, export only `skills/aesthetic-literacy` with `git archive`
and run `sh tests/workflow-pilot/prepare.sh EXPORT NEW_PROJECT` in a fresh
project. Follow the installed index to each file. The index rows, manifest
records and entry metadata matched across both installations, including the
canonical names, three aliases per entry and `standard` evidence levels.

| Entry | Words before → after, including frontmatter | Reading check |
| --- | --- | --- |
| Cassette Futurism | 945 → 923 | The contrast with atomic-age, cyberpunk and high-performance HMI appears once. The limits of still images for motion remain explicit. |
| Space Western | 1,042 → 801 | The comparison still distinguishes frontier staging and travel from analog machinery and grit. The seven cues retain their original wording. The readability and borrowing advice appears once. |

Both entries keep the seven dimensions, accessible surfaces, reduced-motion
fallbacks and all original cues. The UI paragraphs separate the palette from
the type and texture lists. Both CSS color rules retain the purpose of
palette variants without the unrelated borrowing instruction.

Running `python3 scripts/research_inventory.py --editorial --revision REV`
on both commits cleared all 13 findings on the pair. The other five entries
retained the same 35 malformed insertions, five duplicate comparisons, five
CSS findings and five punctuation findings, down to the section and excerpt.
These are advisory observations. The ordinary `make check` passed, including
generated artifacts and 218 tests. Local skills discovery found all three skills.

Research remains separate. Reconcile Space Western’s ten declared works with
its four references before revisiting prevalence. Keep Cassette Futurism’s
proposed motion separate from timing observations until playable evidence is
available. This copy check did not test the two directions on a shared brief.
