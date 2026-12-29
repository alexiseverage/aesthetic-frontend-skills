# Finding the right entry when names repeat

For #320 we took the [buddy list pilot](../shared-prose/README.md) one step further. If two links or rows share a title, can a reader tell them apart before choosing? After opening one, what ties it to its place in the list? Each brief asked for the desktop and phone layout with images missing. The candidates changed two passages about composition. They left controls and behavior alone.

| Brief | Handoffs | Trial change | Decision | Baseline → trial words |
| --- | --- | --- | --- | --- |
| [Harbor festival](aol.txt) | [Baseline](aol-base.txt) · [Candidate](aol-candidate.txt) | [AOL Channel Desktop](aol.patch) | Keep | 1,412 → 1,418 (+6) |
| [Tool loans](office.txt) | [Baseline](office-base.txt) · [Candidate](office-candidate.txt) · [Repeat baseline](office-base-repeat.txt) · [Repeat candidate](office-candidate-repeat.txt) | [Cubicle-Era Groupware](office.patch) | Keep | 1,409 → 1,411 (+2) |
| [Student festival](portal.txt) | [Baseline](portal-base.txt) · [Candidate](portal-candidate.txt) · [Repeat baseline](portal-base-repeat.txt) · [Repeat candidate](portal-candidate-repeat.txt) | [Flash Portal Vernacular](portal.patch) | Keep | 1,412 → 1,416 (+4) |
| [Field journals](vault.txt) | [Baseline](vault-base.txt) · [Candidate](vault-candidate.txt) · [Repeat baseline](vault-base-repeat.txt) · [Repeat candidate](vault-candidate-repeat.txt) | [Psychonaut Vault Web](vault.patch) | Keep | 1,457 → 1,463 (+6) |

## AOL Channel Desktop

Both handoffs qualify each Friday Social with its channel in keyword results. Both show Workshops in the boatbuilding path, distinguish its program from the Sailings timetable and keep local mail separate. The service connects destinations. The Early Internet alternative connects recommendations to a homepage keeper. Both identify the UK Mac emphasis.

The candidate places wrapped utilities directly above the phone heading. The baseline already preserves the path and specifies focus return from mail. The candidate leaves that focus return implicit. **Keep** the existing guidance. Neither handoff needs pictures to locate the event, and the extra layout prescription resolves no further ambiguity.

[AO06 and AO12](../../../../knowledge/aesthetics/aol-channel-desktop.md) show Dan Poynor’s travel template with a separate keyword rail and AOL’s warm UK Mac directory captured by InvisibleUp. The template contains placeholders. The 2015 capture cannot date each graphic. The paired result links and mobile toolbar are proposals.

## Cubicle-Era Groupware

All four replies place the two kits in a structured list, identify the pending kit by number and repeat its name and number in the preview with the stored due date. They specify a local change tied to item 72, a written confirmation and a route back on phones. Nobody invented the date. A channel directory would identify a service destination but leave the work queue unresolved.

The first candidate put 72 on the return command itself, so we repeated the pair. Both candidates name the item on the command. Both baselines already place the command in the context of the selected preview and explicitly retain that preview under Returned. Neither candidate says whether the preview stays open. **Keep** the original. A more descriptive button could help out of context, but this brief established no problem identifying the kit in the preview. The trial also leaves more uncertainty after saving.

[GW01 and GW13](../../../../knowledge/aesthetics/cubicle-era-groupware.md) document IBM’s Notes R4 mail arrangement and Microsoft Outlook 2000 in J. Mellen’s ModemHelp capture. The latter shows a From/Subject strip above the preview. These stills support the hierarchy. They supply no evidence of a return command or offline storage.

## Flash Portal Vernacular

Both first replies separate Iris and Leo in the ranked list, repeat the creator above the stage, store votes by submission ID and announce a save for Iris. Both use a friendly blue portal around the work. The Early Video-Sharing Channels comparison instead organizes uploads around one creator’s profile.

The first candidate repeats Iris on the vote panel before submission. We repeated the pair to check this possible gain. The repeat baseline already names the command “Vote for Iris,” wraps credits with titles and keeps a visible voted badge. The repeat candidate names Iris in the confirmation but leaves the vote group label unspecified. **Keep** the original. The additional pre-vote credit did not recur, and the repeat baseline already ties the vote to Iris before submission.

[FL01 and FL02](../../../../knowledge/aesthetics/flash-portal-vernacular.md) distinguish the ranked and credited current Newgrounds portal from the 2003 design and the friendly blue modules in Web Design Museum’s Miniclip 2001 capture. Those static captures cannot establish working votes, the proposed press durations or a universal palette.

## Psychonaut Vault Web

All four handoffs distinguish a pale, ruled archive with an exploratory frame from Psychedelic poster lettering. Both first replies identify Noor’s journal by title, writer and year within Sky, repeat the attribution above inline notes and keep a route back. Neither claims to have read the fictional notes.

The first candidate assigns a record ID to each contributor. That distinguishes these two writers but leaves multiple journals by one writer ambiguous. We repeated the pair. The repeat candidate gives each record a stable URL. The repeat baseline already gives each record its own ID and repeats it with the byline above the notes. Both wrap complete bylines on phones. **Keep** the original. Repeating the subject in the heading adds context, but the baseline already identifies Sky and the chosen record without imagery.

[PV05 and PV07](../../../../knowledge/aesthetics/psychonaut-vault-web.md) document dated, underlined entries in Peter Meyer’s Serendipity index and the departmental hierarchy in the Hyperreal archive by Lamont Granquist and contributors. The offline disclosure is an application proposal. The first filtered pair’s reported solid sRGB contrasts reproduced at 9.53:1 for blue links on cream in the baseline and 15.2:1 for ink on cream in the candidate. These checks concern different color pairs and say nothing about other states.

## Why the nine passages stay

Each of these four entries has the same nine passages (362 words). We reviewed the [shared wording](../../../../docs/research-inventory.md) against the four decisions above. Each candidate substituted grouping advice for the generic card sentence and a reflow example for the opening of the responsive paragraph. The source profiles, attributions and research dispositions stay unchanged.

| Passage | What a standalone reader still needs |
| --- | --- |
| Connotation | Recognize the historical quotation and distinguish proposed sizes, forms and responsive behavior from evidence. |
| Buttons, cards and fields | Selected edges and text, opaque surfaces, persistent labels, focus and inline errors. The trials tested whether more specific grouping would change which item a visitor could identify. |
| Dividers, links and feedback | Underline destinations. Keep named controls, alert announcements, Escape and focus return for dialogs. These also apply if the example uses only inline content. |
| Responsive layout | Preserve the task when secondary panes move. Allow full labels and errors to wrap, retain 44px targets and 16px form text, and label any essential table scroller. |
| Flags | Keep contrast, theme and reduced-motion responsibilities explicit. The historical samples cannot establish present popularity. |
| Themed components | Remove decorative pictures. Check the channel, item, creator or byline before relying on the surround. |
| Historical claims | Separate proposed tokens, local actions and phone layouts from observed screens. |
| Source copying | Respect marks, creators, personal records and reports. Use original public-facing content. |
| Inaccessible states | Retain warnings about color, texture, target size, fake loading, forced motion and unannounced errors. |

Each entry also retains its system font alternatives, long-name checks and reduced-motion guidance. A handoff can omit safeguards that remain in the installed text.

## Reproduce the comparison

Start from [963f402](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/963f4022fe07f44677ea93f88988d4b5f0ec530c) on each side. In the trial exports only, omit both [`RESEARCH_EXEMPTIONS`](../../../../scripts/validation_common.py) entry paths before copying files. Drop the corresponding rows from `aesthetic-index.md` and filter `aesthetic-manifest.json` entries by slug. Leave summary headers unchanged and outside the comparison. Apply only the linked patch to the filtered candidate with `git apply --unidiff-zero`. Only then use [prepare.sh](../../prepare.sh) to install into a new project for each arm and repetition. Remove index.html, settings.js and theme.css and commit the empty starter with its installed skills. From that project, pass the linked prompt on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. Keep the log and response outside the project.

The original runs used full installs. Both original archive sessions searched across those installs for the fictional title. We discarded that pair and ran the archive brief twice on fresh, filtered packages. The other ten sessions searched the index and read specific entries. We replayed their queries on the filtered index and recovered the same eligible matches. We also checked each retained install against the corresponding filtered export, excluding paths and rows before comparison. Only the target entry differed between each baseline and candidate.

A second reviewer independently identified the same duplicate-name cues for the original directory, groupware and portal pairs. An independent review of the replacement archive pairs confirmed that both baselines preserve attribution and return context and that the candidate shows no consistent gain. All 14 retained handoffs selected the requested canonical slugs and preserved the requested emphases. No run used external research.

The 2026-12-29 runs used Codex CLI 0.166.0, model `gpt-6.3-astra`, effort `none`. The logs show local Literacy, Application, index and requested entry reads. The fictional briefs and handoffs are saved with trailing whitespace normalized. Comparison covered the requested entries and their neighbors, relevant lookup rows and metadata. Word counts split the complete installed file on whitespace.

These judgments concern proposed specifications. No interaction changed. We did not render or operate a project, so label fit, keyboard operation, persistence and announcements are unverified. Reopen a case if a new brief exposes ambiguity in the selected item or its owner. The patches are trial artifacts only. Installed change is zero words per entry. To roll back this record, revert the review commit. No research or package rollback is required.

All four patches reproduced their trial files byte for byte. On review, `make check` passed including strict validation, generated artifact freshness and 226 tests. `skills add . -l --full-depth` found all three public skills.
