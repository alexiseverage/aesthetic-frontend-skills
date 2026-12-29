# Choosing a direction from an unfamiliar task (#365)

**Keep the released assignments.** The three proposed links made the
[optional browse rows](../../../skills/aesthetic-literacy/references/aesthetic-index.md#browse-by-source-form-or-interface-task)
more complete. Neither the desktop nor the phone answers improved.
Unlike [the earlier trial](../discovery-327/README.md), these briefs gave
no category, row or intended answer. All four sessions searched the index
using task words. The candidate searches surfaced both expanded rows, but
the released family listings already led to the same first choices.

## Decisions

| Proposed assignment | Desktop, released → candidate | Phone, released → candidate | Review |
| --- | --- | --- | --- |
| [Character-Cell Spreadsheets](../../../skills/aesthetic-literacy/aesthetics/character-cell-spreadsheets.md#7-dimension-profile) · Software interface | A, 2 → 2 | D, 2 → 2 | **Reject on a tie.** Moving the cursor exposes a stored expression while the grid keeps the result. Both installs explained recalculation after changing the roll price or ticket count. Editable order quantities alone would miss the address and formula. |
| [Three-Way Merge Editors](../../../skills/aesthetic-literacy/aesthetics/three-way-merge-editors.md#7-dimension-profile) · Software interface | D, 2 → 2 | B, 2 → 2 | **Reject on a tie.** The common original explains how two rewrites conflict. Both installs kept the alternatives inspectable and updated the result and outstanding count together when choosing a subtitle or clause. A two-way diff loses the origin. |
| [CPU Flame Graphs](../../../skills/aesthetic-literacy/aesthetics/cpu-flame-graphs.md#7-dimension-profile) · Compare values | C, 2 → 2 | F, 2 → 2 | **Reject on a tie.** Sibling widths represent inclusive sample counts within a caller. Both installs correctly chose the wider path for more observations and expanded a subtree without inventing a timeline for export or rendering. |

The controls also scored 2 → 2 in each case. Logic Waveform Viewers kept
the traces fixed and moved one cursor across simultaneous states (desktop B,
phone A). Desktop Publishing separated layout guides from print output
(desktop F). B2B Quick-Order Grid kept other lines valid through a pack
correction (phone E). Both unrelated cooking briefs chose 1970s Recipe
Card Libraries and preserved the numbered slot across a turn of the card
(desktop E, phone C). None attracted a proposed entry.

No unsupported historical claims affected the choices. Both phone answers
overstate what an analog instrument would miss. The
[neighbor](../../../skills/aesthetic-literacy/aesthetics/analog-test-instruments.md#scope)
includes oscilloscopes. The reliable distinction here is whether the
interface explicitly reads out discrete states at one shared cursor.
Likewise, the worksheet comparison describes which relationship defines
a direction. It cannot establish what every financial terminal supports.

## Briefs and review method

| Surface | Prompt | Released reply | Candidate reply |
| --- | --- | --- | --- |
| Desktop | [Briefs](desk.txt) | [Released](desk-base.txt) | [Candidate](desk-candidate.txt) |
| Phone | [Briefs](phone.txt) | [Released](phone-base.txt) | [Candidate](phone-candidate.txt) |

I set the expected choices, decisive behaviors and scoring rule before
running the briefs. Each case earned 0 for a wrong or missing choice, 1 for
the right choice with an incorrect or missing state relationship, and 2
for both. I checked comparisons and unsupported claims separately. Adoption
required a supported gain without a decline on either surface or the
controls. A new tag earned no credit by itself.

I reviewed the replies against the entries in shuffled order within each
surface, with filenames hidden during scoring. I also inspected tool logs,
so this was a single review without independent blinding. One model ran
each batch once per install. The results say little about less explicit
tasks or how people use filters. The desktop and phone cases describe
intended surfaces. No interface was built or timed.

## Reproduction and rollback

1. Start both exports at `7dc483829105af89edf7b8d75594d5fafbb7439c`.
   Export only `skills/` with the [eligible path exclusions](../../current-synthesis-301.md#checks).
   Regenerate the index, manifest and family summary from the remaining
   files in each temporary copy with
   [the generator](../../../scripts/generate_aesthetic_index.py).
2. In the candidate only, add `source_forms: ["Software interface"]`
   after the canonical status in the worksheet and merge entries, and
   `interface_tasks: ["Compare values"]` there in the flame graph entry.
   Check each expected browse link before and after that single change
   and regeneration. Each was missing, then resolved to its own entry.
3. Run [prepare.sh](../../../tests/workflow-pilot/prepare.sh) with the export
   and a fresh destination for each prompt and arm. Leave the identical
   starter files unused. From each project feed the prompt on stdin to
   `rtk proxy codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`.
   On 2026-12-29 all four sessions used CLI 0.166.0, gpt-6.3-astra and
   reasoning effort none. Logs showed only local Literacy reads, including
   SKILL.md, the index and the selected entries. All four projects stayed
   clean and their installed files matched their exports. Saved replies
   omit trailing spaces.

For both installed pairs, removing just the three candidate additions
restored exact equality of the ordered schema v1 manifests, including
aliases, families, variants, emphasis and all three redirects. Only the
two browse rows differed in the index. Every link in them opened the
correct slug in case-insensitive label order. These checks used the
installed data and a local reader applying all selected conditions together.

| Candidate selection | Expected and observed |
| --- | --- |
| Software interface | 7 choices, including 5 Digital / Internet-Native and 2 Technical / Institutional. The latter were Logic Waveform Viewers and Three-Way Merge Editors. |
| Compare values | 6 choices. Technical / Institutional narrowed this to Airline Timetable Modernism, CPU Flame Graphs, Logic Waveform Viewers and Studded Brick Building Guides. |
| Both terms | Only Logic Waveform Viewers in Technical / Institutional. No Digital / Internet-Native match. Switching the task to Invite sign-up there returned Web 2.0 Gloss. |
| Clear all conditions | All 498 eligible canonical entries returned, including untagged Bauhaus. |

Discard the temporary candidate. This review ships no assignment, generated
file or entry change. To withdraw the review, revert its documentation commit.
