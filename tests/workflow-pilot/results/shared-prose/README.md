# Buddy lists and botanical disclosures

The #318 pilot tested two ways of showing what belongs together. In a compact messenger, can a reader associate a wrapped name with its group, availability and conversation? In a directory with several disclosures, can a reader tell which heading owns the details without relying on color or pictures?

| Held-out brief | Baseline | Candidate | Decision | Installed words |
| --- | --- | --- | --- | --- |
| [Museum staff drill](aim.txt) | [First](aim-base.txt) · [Repeat](aim-base-repeat.txt) | [First](aim-candidate.txt) · [Repeat](aim-candidate-repeat.txt) | Revise [AIM](../../../../skills/aesthetic-literacy/aesthetics/aim-classic-instant-messenger.md) | 1,489 → 1,503 (+14) |
| [Practice rooms](fairy.txt) | [First](fairy-base.txt) | [First](fairy-candidate.txt) | Revise [Fairycore](../../../../skills/aesthetic-literacy/aesthetics/fairycore.md) | 1,411 → 1,429 (+18) |

## AIM

Both baselines resolved Classic AIM to `aim-classic-instant-messenger`, retained the Macintosh emphasis and distinguished conversations with people from the service destinations of AOL Channel Desktop. Both already proposed teams, written presence, striped title bars, wrapping and a separate transcript and composer. The second baseline even retained availability above the exchange on phones.

Both candidates went further. They indented names with their availability, kept the indentation through wrapping and marked the selected colleague with an edge and text. The technician can follow the row to the name and personal away message above the exchange. Those relationships still work without a buddy icon. The proposals draw on [AM02 and AM01](../../../../knowledge/aesthetics/aim-classic-instant-messenger.md), respectively William Lovett’s Macintosh screenshot with bold group labels and triangles and Masaaki Shinjo’s Windows screenshot with separate windows. The first candidate explicitly separated those platforms. Neither treated the phone layout as historical.

The first candidate confirmed local saves inline but left announcements and draft retention implicit. That prompted a second pair on fresh installations. Both repeat replies explicitly announced saves and retained drafts. A second reviewer independently compared both pairs and agreed on the grouping gain and the first reply’s omission. Keep the installed live-region instruction. A short handoff can still miss it.

## Fairycore

Both replies mapped Enchanted woodland aesthetic to `fairycore` and distinguished airy construction from Cottagecore’s domestic materials. Both kept the dark emphasis and qualified the full theme as a proposal. The baseline already had tapered controls, an opaque panel, a wrapping room name beside a chevron, keyboard focus and reduced motion. Its branching divider joined the hours and instructions to one another.

The candidate joined both details to **their room heading** and shortened the tips on phones to protect space for the label. The relationship survives without an illustration. In [FA11](../../../../knowledge/aesthetics/fairycore.md), Angela Jarman’s *Ariana Sage Lavender Copper* separates transparent panels with open intervals. The stem, breaks between groups and responsive treatment are proposals. The reply mentioned open intervals but did not specify exactly where every gap falls. The four reported solid text contrast ratios reproduced to the stated precision. No loss in the requested decisions was apparent in this single pair.

## Nine shared passages

At [b901257](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/b901257b2584ace93d3ac5246cf56e91b393321e), the nine [shared prose lines](../../../../docs/research-inventory.md) account for 362 words in each entry. Review each line against what would be lost if a reader installed only Literacy.

| Passage | AIM | Fairycore |
| --- | --- | --- |
| Connotation | Keep the distinction between proposals and historical values. | Keep the same distinction for garments translated to a screen. |
| Buttons, cards and fields | Revise for grouped presence and selected rows. | Revise for grouping by heading and a readable center. |
| Dividers, links, dialogs and feedback | Keep the independent keyboard, alert and naming safeguards. | Replace only the generic divider sentence with the stem and gap example. Keep the safeguards. |
| Responsive layout | Revise for wrapped names and a recipient visible apart from the list. | Revise for shorter tips and a clear disclosure marker. |
| Flags | Keep the limits on dark mode and trend claims. | Keep those limits even when proposing a dark treatment. |
| Generic themed components | Keep the check against relying on icon art. | Keep the check against relying on illustration. |
| Historical overclaim | Keep proposed dimensions separate from client evidence. | Keep proposed timing separate from still imagery. |
| Source copying | Keep personal messages and protected marks out. | Keep the instruction to make original assets. |
| Inaccessible states | Keep the explicit cautions about targets, color, motion and errors. | Keep those cautions for translucent ornament and reveals. |

Both entries retain local font fallbacks, readable text, persistent field labels, visible focus, inline errors, named controls, Escape and focus return for dialogs, touch sizing and reduced motion. The installed metadata, actions and timing stayed fixed. A subsequent dated v1 update to each profile records the November observations and the proposed grouping rules. Neither research disposition changed.

## Repeat or roll back

On 2026-12-29 each trial started from the revision above. For a candidate, substitute only the corresponding installed entry from this change. Use [prepare.sh](../../prepare.sh) separately for each run, remove the three listening-room files and commit that clean handoff fixture. Only the installed skills remain. From there run `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` with the linked brief on stdin. CLI 0.166.0 reported `gpt-6.3-astra` and reasoning effort `none` throughout. The logs showed project Literacy, Apply, index and both requested entry reads, with no outside research or example inputs. All six projects stayed clean. Saved replies normalize trailing whitespace.

The paired evidence concerns specifications. On review, we repeated the [eligible installed comparison](../../../../docs/current-synthesis-301.md#checks) on fresh exports of `b901257` and `205df09`. We also applied the same path and row filters to each of the three saved pairs **before** reading entry files or comparing anything. All 498 canonical entries and three redirects had matching manifest records and index rows. The fresh exports differed in just the two intended entries. Each saved baseline matched the eligible baseline export. Each saved candidate changed just its own entry to the corresponding bytes from `205df09`. The later v1 profile updates left these outputs unchanged (`963f402` to `fb7d491`).

## Supplementary render and audit

These original, hand-authored examples test the candidate composition in isolation. They add no independent agent trials, paired render evidence or estimate of improvement. They use fictional data, local font stacks, no external artwork and immediate state changes. Run `node check.cjs OUTPUT_DIRECTORY` here with `@playwright/test` and its matching Chromium installed. The [check](check.cjs) uses a temporary profile with browser sandboxing enabled.

| Example | Desktop at 1100 px | Narrow at 320 px, doubled text |
| --- | --- | --- |
| [Macintosh emphasis](teams.html) | [Saved reply](reply-1100-100.png) | [Saved reply](reply-320-200.png) |
| [Dark Fairycore](rooms.html) | [Both rooms open](rooms-1100-100.png) | [Both rooms open](rooms-320-200.png) |

Chromium passed at both widths, each at 100% and 200% root font size with reduced motion. We checked local overflow and target heights, and inspected the linked renders for collisions. Tab and Enter selected the long screen name and focused the conversation heading. The transcript and inset composer sit apart, while the indented status and selection edge keep the person recognizable without an icon. Space saved “Ready” to the local draft. The status text appeared and returning to the same person retained the value. The narrow example stacks the windows. A saved draft lives only until reload. Screen reader speech was not tested.

In the directory, Enter and Space opened separate rooms. Closing the second left the first room’s key instructions visible. Even at doubled type, each label cleared its chevron. A fine stem branches twice below each tapered heading and stops before the next, so the two sets of instructions remain distinct. The marker, text cue and outline distinguish state from focus without relying on color.

Two findings in the supplementary implementation were resolved before recording these renders.

1. The selected buddy initially had a pressed state but lacked the visible word “Selected”. Corrected the text insertion and checked both signals.
2. The translucent tip extended past the heading’s box. Brought the tip inside the horizontal bounds, then checked local fit and marker clearance again.

## Rollback and checks

Word counts split the complete installed Markdown on whitespace. For independent rollback, restore just the affected entry from b901257, retaining the trial record. Repository checks were separate from editorial decisions. `make check` passed, including strict validation, generated artifact freshness and 218 tests in the initial pilot. The review run passed 223 tests and explicitly required strict v1 validation for both revised profiles. `skills add . -l --full-depth` found all three public skills.
