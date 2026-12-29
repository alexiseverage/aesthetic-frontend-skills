# Which crew can help? (#323)

**Revise [Space Western](../../../../skills/aesthetic-literacy/aesthetics/space-western.md). Keep [Cassette Futurism](../../../../skills/aesthetic-literacy/aesthetics/cassette-futurism.md) fixed.** Both baselines already solved the dispatch problem. The gain was explaining why to leave space between the places and what to keep together when that space disappears. The candidate ties the stormbound approach to an inspected work and explains how to recognize a stop without desert scenery. Both trials retained the equipment alternative.

## One decision, two readings

In the [held-out brief](brief.txt) a survey crew needs an antenna. The launch 40 km away lacks one. The crew 95 km away can help. In the installed example a mechanic might fix a drive before a crossing. The trial changes the job, direction of supply and setting. It holds the four colors fixed and removes dust and illustrated ships.

| Reading | Evidence | Proposed transfer and visible failure |
|---|---|---|
| Frontier stop | In [Rebel Galaxy Outlaw](../../../../knowledge/aesthetics/space-western.md#rebel-galaxy-outlaw), compare the signed workshop and ship in `outlaw-4` with the charge and refueling in `outlaw-5`. The [wet approach](../../../../knowledge/aesthetics/space-western.md#wet-approach) keeps the road legible in a blue storm. [Firelight](../../../../knowledge/aesthetics/space-western.md#firelight) needs no shop. | Put the stranded crew across open ground from the couriers. Keep distance, stock and action together under each place. If both launches look equally available after hiding stock, the route drawing alone cannot tell a dispatcher which crew can help. |
| Equipment | In [Crew Data Stick](../../../../knowledge/aesthetics/cassette-futurism.md#crew-data-stick) the matched pieces suggest exchange. The casing mark and small readings remain distinct in monochrome. Compare [lifeboat control banks](../../../../knowledge/aesthetics/cassette-futurism.md#lifeboat-interior) and [a real terminal](../../../../knowledge/aesthetics/cassette-futurism.md#terminal-photograph). | Load a request under fixed casing legends. When it leaves, clear the job readings and retain the dispatch record. Setting every reading like a permanent legend obscures what the cartridge changes. |

These are bounded interpretations. The [Falcon comparison](../../../../knowledge/aesthetics/space-western.md#the-empire-strikes-back--comparison-only) shows equipment in a cockpit and a formal approach at Bespin. Neither establishes a supply stop. Star Wars accounts for 24 of the 30 works. Cobb accounts for 14 of the 25 equipment references. Stills establish no supply distances, scarcity rule, cartridge mechanism or timing. No new evidence or reproductions entered either study.

## Paired handoffs

| Session | Starting install | Changed install |
|---|---|---|
| First | [Baseline](base.txt) | [Candidate](candidate.txt) |
| Fresh repeat | [Baseline](base-repeat.txt) | [Candidate](candidate-repeat.txt) |

All four replies mapped the aliases to the correct slugs, chose Space Western, treated stormbound as an emphasis, retained the palette and gave Needle Rock the viable launch. Each kept verification of the cargo, origin and destination. The proposed timings remain suggestions. The small-text warning about rust on tan reproduces at 4.25 to 1.

1. The first baseline already had a route board, written distances and a complete slip. The candidate used a station sign and angled approaches across open ground. The storm occupied that gap. The phone retained both depot boards. Loading a job changed readings under fixed legends in the neighboring interpretation.
2. That strong baseline prompted a repeat. The second baseline also kept stock and action together and specified generous gaps. The candidate again explained the gap as the crossing, contrasted near shortage with distant help after removing decoration and kept the job on a removable cartridge. Both candidates referred to the workshop and the storm approach as separate observations. “Storm-obscured” is their interpretation of the weather. The road remains visible.
3. There was no clear gain in task completion or recognition. One repeat baseline explicitly called for keyboard focus. The candidates omitted that reminder. The proof checks focus separately. Neither reply set warrants a general claim about model behavior or usability.

A second agent read four randomly ordered, title-free excerpts from the first pair before seeing the key. They covered construction, desktop and phone, ending before the decoration discussion. The reviewer recognized both directions in order. Excerpts 1 and 2 were the baseline and candidate stops. Excerpts 3 and 4 were the candidate and baseline consoles. The reviewer preferred 2 for spatial specificity and 3 for the distinction between legends and data. The baseline excerpts made cargo verification clearer. The first candidate gave the verification text once for both versions, outside the excerpts. The reviewer knew the two possible directions. This was a recognition check with one reviewer.

### Follow-up on the final entry (#332)

The two pairs above used the pilot text. Review at `23daebb` found that it dropped guidance on genre quotation. The final entry restores the Western influence and shows how repeating a bounty notice can turn homage into parody. It keeps the warning about assumptions of danger or settlement.

A [fresh handoff](candidate-final.txt) with the same brief and settings retained both alias matches, the stormbound emphasis, the open crossing and whole stops on phones. It chose Needle Rock, kept the receipt and distinguished the cartridge readings from fixed legends. It separated suggested timing from the stills and supplied a reduced-motion fallback. Keyboard focus remained implicit. This single follow-up checks for regression on the dispatch task. The brief does not test whether readers recognize parody.

## Working illustration and aesthetic audit

Open [dispatch.html](dispatch.html) for the stop or append `?version=console` for the equipment. These are original manual illustrations based on the decisions above. They cannot establish an agent gain. No external art or fonts are required. State lasts until reload.

| Surface | 1100 px | 320 px, 200% text, no gradients or shadows |
|---|---|---|
| Stormbound stop | [Assigned](yard-1100.png) | [Assigned](yard-320.png) |
| Job reader | [Assigned](console-1100.png) | [Assigned](console-320.png) |

The sign, two approaches and space around the stop give way to stacked notices on phones. Written distances and stock remain with their crew. The reader retains its casing and separates permanent lettering from inset data even with shadows off. Ejecting the job clears all five readings, including the destination, and removes the action. Before assignment the record says “No job loaded” until reinsertion restores “Pending” and enables assignment. After assignment the sent record survives ejection and the restored action remains disabled.

1. **Resolved.** The first route lines met between depots. Reversing the diagonals connects the request to each depot.
2. **Resolved.** The first narrow sign broke Observatory and Maintenance mid-word. The narrower sign uses less padding and a smaller heading. Both words now fit at doubled text.
3. **Resolved.** The assigned control still read like an instruction. It now says “Needle Rock assigned” visibly and by accessible name, retains focus and ignores repeat activation.
4. **Resolved in #332.** A keyboard check caught the destination still visible as a casing legend on ejection before assignment. The destination now occupies its own inset reading. The updated console captures show the assigned state.

Run `node check.cjs OUTPUT_DIRECTORY` here with an existing output directory, `@playwright/test` resolvable and its Chromium installed. The [check](check.cjs) uses a temporary profile and browser sandboxing. All 16 combinations passed across both versions, both widths, standard and doubled root text, with and without CSS imagery and shadows. Doubled text used reduced motion. Both versions settle immediately. Tab, Enter and Space exercised the controls. The #332 rerun checked focus, status contents, ejection and reinsertion before and after assignment, and target height. The [shared layout check](../check-layout.cjs) covered local overflow and text rectangle collisions. Review of the saved captures supplemented those checks. Screen reader speech, other engines and live dispatch were outside the trial.

## Reproduce and roll back

Start from `fd65eaf72fec25dc18b8155741c9a1cd0dcc6efd`. Replace only the Space Western entry with `f0ad0ee` for the paired pilot or `596fdbc` for the final follow-up. Splitting the complete installed Markdown on whitespace gives 801 words at baseline, 753 in the pilot (−48) and 790 in the final entry (−11 from baseline). Cassette Futurism changed by zero. Revert `596fdbc` to return to the pilot. To withdraw the entire guidance change and reader check, revert `596fdbc` followed by `f0ad0ee`. Keep the pilot record and both earlier research reviews.

On 2026-12-29 each run used a fresh eligible export. Before installation omit the exempt filenames from `validation_common.RESEARCH_EXEMPTIONS`, filter manifest entries by slug and remove index lines containing either slug case-insensitively. Set the temporary manifest and index full counts to the retained canonical count. Leave the published artifacts untouched. Run [prepare.sh](../../prepare.sh) separately per export, remove the three listening-room files and commit the clean fixture. Feed the linked brief to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` from each new project.

CLI 0.166.0 reported `gpt-6.3-astra` and effort `none` in four distinct sessions. Logs showed installed Literacy, Application, local lookup and both entries. No outside examples or research were read. All four projects stayed clean. Replies normalize trailing whitespace. The [eligible comparison](../../../../docs/current-synthesis-301.md#checks) matched 498 canonical files and three redirects by identity, all 501 ordered manifest records and 537 index table lines. Only the intended installed file differed in bytes. Repeats matched their respective installs. For the follow-up, copy the filtered pilot package, substitute the final entry and prepare another fresh project. The fifth session matched the CLI, model, effort and project-only reads. The project stayed clean and its installed bytes matched that package. Only Space Western differed from the pilot.

The reader check failed on the cleaned entry and passed on the revision. Both supporting profiles passed strict validation with explicit v1. Repository checks passed separately with 231 tests in the pilot and 232 in the #332 rerun. Generated artifacts stayed current. Local full-depth discovery listed Literacy, Application and Audit.
