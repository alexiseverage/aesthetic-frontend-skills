# Discovering a direction from a project brief (#393)

**Keep the existing assignments.** Two independent agents chose the same six
directions and explained the deciding interaction in each. The three
additional links in the [browse rows](../../../skills/aesthetic-literacy/references/aesthetic-index.md#browse-by-source-form-or-interface-task)
would increase coverage. This exercise found no gain in unaided selection.

[Six project briefs](projects.txt) · [Baseline reply](baseline.txt) · [Candidate reply](candidate.txt)

| Proposed link | Baseline → candidate | What the project needs |
| --- | --- | --- |
| A. [NPS Unigrid](../../../skills/aesthetic-literacy/aesthetics/nps-unigrid.md#information-structure--interaction) under Printed publication | 2 → 2 | Yellowstone repeats locator numbers in its notes. Both phone guides kept the issuer visible and carried the tapped landing number from the map into its access notes. A resort panorama would put terrain and connections first. |
| C. [Christmas Wish Book Catalogs](../../../skills/aesthetic-literacy/aesthetics/christmas-wish-book-catalogs.md#frontend--ui-guidance) under Organize a collection | 2 → 2 | The same printed key identifies a gift in the picture and the listing. Both phone designs marked that pair on save and kept the chosen finish. Only the candidate specified every field on the resulting list. Both preserved the relationship. Signed resource reviews would help evaluate a tool but offer less guidance on tracking saved gifts. |
| E. [Commander-Style File Managers](../../../skills/aesthetic-literacy/aesthetics/commander-style-file-managers.md#information-structure--interaction) under Software interface | 2 → 2 | Separate framed locations and a common command strip suit moving an intact scan. Both desktop designs showed the selected file in its receiving folder and confirmed the path. Parallel revisions of one document would call for a merge editor. |

The three controls also scored 2 → 2. In B, Napster-Era P2P Clients linked
size and bitrate to the chosen host in the queue. In D, Airline Timetable
Modernism kept operating days and exceptions together within the ferry
season. In F, 1970s Recipe Card Libraries preserved the divider and slot
across a flip. No comparison depended on an unsupported historical claim.
The interactions are design proposals.

## Review and limits

Before either reply, fix the six expected entries and relationships above.
Score 0 for a wrong or absent choice, 1 for the right choice without the
decisive interaction and 2 for both. Review neighboring options and factual
support separately. Require a supported improvement on the relevant case
with no loss elsewhere. Retain existing assignments on ties.

On 29 December 2026 two fresh Codex agents in the same model environment
each received only their own project path and instructions to follow its
task. Neither brief named a row, an expected direction or a trial arm.
One reviewer scored the replies in shuffled order with filenames hidden,
then checked attribution and the cited distinctions. Each arm ran once.
These specific constraints may make discovery easier than a short query.
The results do not measure human use of the filters or test a rendered UI.

## Repeat the exercise

1. Use commit `fba38359a122fee0fc2c40f8035be6466111e5e3`. Export
   `skills/aesthetic-literacy`, `scripts/generate_aesthetic_index.py` and
   `scripts/validation_common.py` into two temporary directories, following
   the [eligible path exclusions](../../current-synthesis-301.md#checks).
   In the candidate only, insert the proposed terms above after each
   canonical status line. Use `source_forms: ["Printed publication"]`,
   `interface_tasks: ["Organize a collection"]` and
   `source_forms: ["Software interface"]` for A, C and E respectively.
2. In each export run `python3 scripts/generate_aesthetic_index.py`.
   From the checkout run [prepare.sh](../../../tests/workflow-pilot/prepare.sh)
   as `sh tests/workflow-pilot/prepare.sh EXPORT NEW_PROJECT` for each arm.
   Copy [projects.txt](projects.txt) to each project as `TASK.txt`. Give
   each fresh agent its own directory and the task. Save the replies
   separately. Both installed skill trees remained unchanged.
3. Run `python3 docs/catalog-pilot/discovery-393/check.py BASE_PROJECT CANDIDATE_PROJECT`
   with the two project paths. The [check](check.py) verified that removing
   only the proposed assignments restored identical ordered manifests,
   including variants, aliases and three redirects. The index changed
   only in the three reviewed rows. Links remained in label order.

| Selection | Baseline | Candidate |
| --- | ---: | ---: |
| Printed publication | 3 | 4 |
| Software interface | 5 | 6 |
| Organize a collection | 4 | 5 |
| Either of those sources individually with Organize a collection | 0 | 0 |
| Software interface with Compare values | 1 | 1 |
| The preceding pair within Digital / Internet-Native | 0 | 0 |
| Software interface with Invite sign-up | 1 | 1 |
| Clear all filters, eligible canonical entries | 498 | 498 |

Discard the temporary exports. This decision changes no installed data
and leaves the [earlier computing trial](../discovery-365/README.md) intact.
