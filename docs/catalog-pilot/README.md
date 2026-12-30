# Catalog pilot rollout decision

Keep the lookup corrections and the evidence-language audit. Keep the six revised entries, discovery facets on seven reviewed entries, and the Swiss International / Risograph schedule study. Expand the editorial format selectively. In three paired briefs the original package already chose the right identities, preserved the defining relationships, and handled the product constraints. The clearest additional value was in what a developer or illustrator could do with the answer.

## How the briefs were run

The reviewed package was `69373aeadab8f9a764295bcedba4009ad28a9b62`. The delivered package was `56d220fdf6cdc499da0484a627bae2840612c682`. For each revision, copy its two directories under `skills/` into an empty project's `.agents/skills/`. From that project, run Codex CLI 0.166.0 once with the complete brief file as input. Set `briefs` to the brief file path and `answer` to the desired output path.

```sh
codex exec --ephemeral --ignore-user-config --skip-git-repo-check --sandbox read-only -o "$answer" - < "$briefs"
```

Both sessions used CLI defaults for the model and reasoning effort. Their logs reported `gpt-6.2-sol` and `none`, respectively. Both sessions read the installed skills and local references. The instructions restricted sources to that installation.

The seed-bank intake form tested transfer beyond the Risograph showcase, which lets a visitor make a two-ink proof. The model received the product brief and no showcase code. These are the original prompts and answers. [Briefs](briefs.txt) · [Before](before.md) · [After](after.md)

## Paired editorial scores

For **identity**, 2 means the answer selects the requested entry or resolves both branches of the question. For **construction**, 2 means it explains how the defining elements work together. For **constraint**, 2 means its concrete handoff preserves the relationships the user needs under the stated conditions. A score of 1 means partial and 0 means missing or contradictory. **Unsupported claims** counts identifiable factual claims lacking support in the relevant entry or profile. Proposed measurements, colors, and explicitly fictional services are design choices. Any design meeting these criteria can earn full credit.

| Brief | Identity, before → after | Construction | Constraint | Unsupported claims |
|---|---|---|---|---|
| Glossy community launch | 2 → 2 | 2 → 2 | 2 → 2 | 0 → 0 |
| Regional bus schedule at 320px | 2 → 2 | 2 → 2 | 2 → 2 | 0 → 0 |
| Seed-bank intake and validation | 2 → 2 | 2 → 2 | 2 → 2 | 0 → 0 |

- **Launch.** Both answers ask a single question and assign shine to either an invitation to participate (Web 2.0 Gloss) or a luminous setting (Frutiger Aero). The first already puts a join button beside member posts and signup fields on a solid inner surface. The revised answer explains how to crop the scene on a phone while retaining its reflection and places the button highlight above the label. A separate mobile book-swap exercise also selected both directions correctly with either package.
- **Schedule.** Both keep the operator, validity window, time basis, service days and exception associated with the departure and destination after reflow. The first adds an arrival time and a trip ID. The revised example makes the route–destination relationship explicit and places the dagger beside the date it excludes. A day selection changes which runs appear while preserving their operating conditions. A different, clearly labeled row or card would satisfy the same task.
- **Intake.** Both answers describe separations on shared stock, reserve quiet paper for values and errors, and preserve an invalid edit. The first explicitly grows the name field, clears the error after correction and specifies keyboard focus. The revised answer gives the illustrator two deliverables, the aligned separations and a composite proof. It confines the blend to the artwork and cites the black and blue overlap in Radim Pesko's *Rabbit Duck Turtle*, documented in the [Risograph profile](../../knowledge/aesthetics/risograph.md). Its name wraps above the edit field, leaving the behavior of the long editable text less explicit.

These were single, unblinded runs at each revision, using one model and the same three prompts in the same order. Two briefs named the aesthetic. The third explicitly requested a deciding question. The scores support judgments about these answers. They supply no estimate of unaided selection rates, visitor preference, or average model improvement.

## What the six entries contributed

| Entry | Decision for future edits |
|---|---|
| [Early Internet](../../skills/aesthetic-literacy/aesthetics/early-internet.md) | **Adopt** the named keeper, annotated links and route back to a collection. They make the directory usable even with images disabled. Keep the MySpace distinction tied to the visitor's purpose. The historical support comes from written accounts and period documentation. |
| [Frutiger Aero](../../skills/aesthetic-literacy/aesthetics/frutiger-aero.md) | **Adopt** the relationship between light source, rim and opaque working surface. The phone crop in the revised answer shows a use beyond the entry's weather example. |
| [Web 2.0 Gloss](../../skills/aesthetic-literacy/aesthetics/web-2-gloss.md) | **Adopt** the gloss around an action and the adjacent evidence of what members contribute. **Revise** how neighboring entries share a deciding question when both will be read together. The Frutiger Aero and Web 2.0 Gloss entries currently print it in full. |
| [Risograph](../../skills/aesthetic-literacy/aesthetics/risograph.md) | **Adopt** optional image-making guidance when an observed work changes what one would commission. Requesting two separations and a proof is actionable. A future review should try a product further from the entry's registration form to test more distant transfer. |
| [Airline Timetable Modernism](../../skills/aesthetic-literacy/aesthetics/airline-timetable-modernism.md) | **Adopt** a constrained example that traces one service from the index to its day, departure and exception. **Revise** repeated lists of fields across the rule, mobile example and interaction paragraph. Use the latter to explain what the day filter changes. |
| [Logic Waveform Viewers](../../skills/aesthetic-literacy/aesthetics/logic-waveform-viewers.md) | **Adopt** the interaction example. In a separate greenhouse brief both packages supported reading a vent and fan on a shared time axis. The revised answer explicitly advanced to the next edge in either lane, updated both readouts, and kept the recorded traces fixed. |

Across the six Markdown files, a whitespace-delimited count including frontmatter, headings and code grew from 4,689 to 5,113 words (+424). Early Internet and Risograph became shorter. Logic Waveform Viewers grew from 437 to 668. The count measures document length. Reading time was not observed. **Retain** the seven core dimensions and a short relational rule. Use the closest-neighbor question when its answers change a design decision. Keep connotation and typography when each resolves a separate choice, such as contributor voice or keeping a state label from shifting a waveform's time origin. **Drop** any catalog-wide requirement for both optional sections, repeated demo directions, or a fixed question in every related entry. Introduce the next optional section only where an editor can demonstrate a product decision it changes.

## Discovery, evidence and comparison

| Addition | Verification and rollout decision |
|---|---|
| Generated family summary and package discovery | **Adopt.** Full-depth skill discovery listed the literacy and application skills. Counts and representative memberships in the installed summary matched all eight families. For example, the Digital / Internet-Native count changed from an incorrect 60 to 62. There were 372 full entries, one compatibility redirect and 908 declared aliases. The redirect is excluded from family counts. [Installed index](../../skills/aesthetic-literacy/references/aesthetic-index.md) |
| Canonical lookup, aliases, redirects and named variants | **Adopt.** Installed handoffs mapped the exact label Web 2.0 Gloss and the alias “beta aesthetic” to `web-2-gloss`, the slug `swiss-international` to its own entry, and `quiet-luxury` to `warm-minimalism`. Outrun selected `synthwave` with a receding road and stable foreground controls. Both earlier and revised runs found those outcomes. The revision gives the named emphasis a discoverable index row and validates collisions. |
| Evidence language | **Adopt.** The 52 top-level profiles with zero inspected artifacts at baseline match the 52 audit rows and still record zero. Early Internet documents its written sources. Of the other 51, 35 used percentage bands and 16 labeled proposals “Common.” The audit distinguishes counts of artifacts or format dimensions from claims about prevalence, and gives each profile a separate research need. [Audit and dispositions](../zero-artifact-profile-audit.md) |
| Pinned aliases and gallery search | **Adopt.** The pinned public source `8cda067aad473216828a5fc64395a71ff238badc`, the delivered manifest and the consumer snapshot matched on all 373 records, including aliases and optional facets. In a production browser run, “beta aesthetic” opened one canonical Web 2.0 Gloss result under its family. A conflicting family gave an empty state and clearing restored the gallery. [Manifest](../../skills/aesthetic-literacy/references/aesthetic-manifest.json) |
| Source form and interface task | **Adopt the pilot and review further assignments individually.** Seven entries carry 13 reviewed assignments in total, seven for source form and six for interface task. “Print process” finds Risograph. “Compare values” finds timetables and waveforms. “Organize a collection” finds Early Internet and Entomological Specimen Drawers across families. In the browser, “Personal homepage” plus “webcore” narrowed that set to Early Internet, and a conflicting family cleared the results. “Software interface” plus “Invite sign-up” and “beta aesthetic” returned Web 2.0 Gloss. Clearing filters restored untagged Bauhaus, which opened by name. |
| Curated same-content study | **Adopt this comparison.** Both editions give the same three sessions on 12 June 2027. To find the 13:30 Sound workshop, the reader follows a time column in the Swiss edition or a stacked event block in the Risograph edition. Each reveals Studio B and the 14:45 end time. Browser checks opened and closed sessions by keyboard, jumped to each edition at 320px without page overflow, reached the design notes by Tab on desktop, and returned to the filtered gallery. Broader demand for further studies remains unmeasured. |

The package passed strict validation, generated-file freshness and 106 tests. The compiled gallery passed 28 browser checks covering discovery, navigation, comparison and link contrast. These checks establish what a visitor can reach and operate. Observing people use the study would answer the separate question of whether it helps them choose.

## Follow-up on unaided discovery

[Three computing assignments tested without a category hint](discovery-365/README.md)
tied the released choices on both desktop and phone briefs. Existing assignments stayed in place.

[Visitor guides, gift lists and file transfers](discovery-393/README.md)
also tied. The paired replies and a repeatable check cover three proposed
assignments, three controls and empty filter intersections.
