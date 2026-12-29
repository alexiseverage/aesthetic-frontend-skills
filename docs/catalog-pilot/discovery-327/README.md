# Finding collections and software through the installed index (#327)

The two existing browse rows now offer three additional ways to start a
brief. [The index](../../../skills/aesthetic-literacy/references/aesthetic-index.md#browse-by-source-form-or-interface-task)
still lists only reviewed examples. A gap in a row says nothing about the
rest of the catalog.

## Assignment decisions

- **Accept [1970s Recipe Card Libraries](../../../skills/aesthetic-literacy/aesthetics/1970s-recipe-card-libraries.md#frontend--ui-guidance) for “Organize a collection”.**
  “Keep category, card number, title and current position available as text.”
  For a family meal planner, let the cook save a numbered dessert and find it again behind the same divider. A photo gallery alone loses the filing system.
- **Accept [Wunderkammer / Cabinets of Curiosities](../../../skills/aesthetic-literacy/aesthetics/wunderkammer.md#frontend--ui-guidance) for “Organize a collection”.**
  “Repeat the selected object’s inventory number and title on its label plate and provenance slip.”
  For a teaching collection, let a student open a drawer and trace an instrument to its acquisition notes. A uniform grid of antique pictures loses the link between object, compartment and record.
- **Accept [Napster-Era P2P Clients](../../../skills/aesthetic-literacy/aesthetics/napster-era-p2p-clients.md#7-dimension-profile) for “Software interface”.**
  “Search criteria lead into rows and columns of filename, size, bitrate, duration, peer, source count, connection or status.”
  For an archive of public-domain texts, let a reader filter by filename, select a source and queue an edition. A music player skin without those operations would miss the source form.

All three proposed mappings have direct support. No additional assignments
were evaluated. In particular, using a cabinet or printed card on screen
doesn't by itself make the source a software interface.

## Held-out choices

| Browse row | Baseline | Candidate | Review |
| --- | --- | --- | --- |
| [Organize a collection](collection.txt) | [Reply](collection-base.txt) | [Reply](collection-candidate.txt) | The supper club and mixed exhibition both moved from no match to Recipe Card Libraries and Wunderkammer respectively. The replies connected serial lookup to the two card faces and object labels to uncertain provenance. The personal link guide stayed Early Internet. Both rejected the standalone poster. |
| [Software interface](software.txt) | [Reply](software-base.txt) | [Reply](software-candidate.txt) | The field recording exchange moved from no match to Napster-Era P2P Clients, connecting peer and file size columns to the queue. Both selected Logic Waveform Viewers for simultaneous signals and rejected the chalk menu. |

These are two paired prompts, with several cases per prompt. They test
selection **within a specified row**. They don't establish that someone
will pick that row unprompted, or how well a design will work. The offline
catalog is a proposed use of local files. No transfer was attempted.

## Reproduction and rollback

Start at `677f60cca9511694a8e02debe90d32d4dddf4740`. The candidate is
`465339894332b0f4ae5806e385c7fe42b641a2ee`. Revert that commit to withdraw
the three assignments, generated listings and matching tests together.

For each revision export only `skills/aesthetic-literacy` using the
[eligible path and row filters](../../current-synthesis-301.md#checks).
Run [prepare.sh](../../../tests/workflow-pilot/prepare.sh) separately for
each prompt and revision. Leave the starter files unused. In each new
project feed its prompt to `rtk proxy codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` on stdin.
On 2026-12-29 all four sessions used CLI 0.166.0, `gpt-6.3-astra` and
reasoning effort `none`. Tool logs showed the local Literacy skill, the
requested row and linked entry reads only. The four projects stayed
clean. Saved replies normalize trailing whitespace.

After filtering, both pairs had the same 498 canonical entries and three
redirects. The ordered schema v1 records differed only by two
`interfaceTasks` additions and one `sourceForms` addition. Only the two
reviewed rows changed, retaining label order. Exact labels, aliases,
families, redirect targets, the Web 2.0 Gloss subset of Frutiger Aero and
Outrun's Synthwave emphasis still resolved. Only the three frontmatter
lines changed in the entries. The generator refreshed all outputs together
and left SKILL.md unchanged. Vocabulary and guidance prose stayed intact.

The repository check passed, including cross-family lookup tests and
generated output checks. Skills CLI discovery found all three skills in
the repository and just Literacy in the isolated candidate package.
