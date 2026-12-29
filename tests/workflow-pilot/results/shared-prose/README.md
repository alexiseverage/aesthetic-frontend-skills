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

Both entries retain local font fallbacks, readable text, persistent field labels, visible focus, inline errors, named controls, Escape and focus return for dialogs, touch sizing and reduced motion. No research profile, disposition, metadata, action or timing changed.

## Repeat or roll back

On 2026-12-29 each trial started from the revision above. For a candidate, substitute only the corresponding installed entry from this change. Use [prepare.sh](../../prepare.sh) separately for each run, remove the three listening-room files and commit that clean handoff fixture. Only the installed skills remain. From there run `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` with the linked brief on stdin. CLI 0.166.0 reported `gpt-6.3-astra` and reasoning effort `none` throughout. The logs showed project Literacy, Apply, index and both requested entry reads, with no outside research or example inputs. The paired skill trees differed only in the intended file. All six projects stayed clean. Saved replies normalize trailing whitespace.

These are judgments about specifications. The changes concern composition only. We did not change interactions or render an edit for an audit. Physical fit, keyboard operation and announcements remain unverified. No general improvement rate follows from these runs.

Word counts split the complete installed Markdown on whitespace. For independent rollback, restore just the affected entry from b901257, retaining the trial record. Repository checks were separate from editorial decisions. `make check` passed, including strict validation, generated artifact freshness and 218 tests. `skills add . -l --full-depth` found all three public skills.
