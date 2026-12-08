# Authoring aesthetic research and guidance

Use version 1 for new profiles, promotions to canonical entries, and substantive revisions. Review a change as substantive when it changes source attribution, the scope or basis of a claim, a defining relationship, a neighbor boundary, or the guidance that a designer can apply. Treat old spelling or link repairs as routine maintenance.

## Evidence, guidance and editorial history

1. Count distinct, useful, fully inspected works. Associate crops, spreads, copies and video frames with the underlying work. Keep different works on a shared page separate when each has an identifiable locator. Use ten qualifying works as the ordinary research floor and thirty as a working target. For motion-dependent work, seek three independently useful playable or interactive sources where available. Before confirming a defining trait, check sample coverage, contrasting examples and the uncertainty introduced by scarce or concentrated evidence. Existing attributable Markdown can qualify as evidence. Document specific limitations and leave scarce candidates in draft while their identity is unresolved.
2. Start with a dated synthesis that names a defining relationship, attributes it and gives the strongest qualification. Record what the name denotes and distinguish dates of practice, naming and revival where the evidence supports them. Preserve local wording and attributed disagreement. Use the work and claim record for stable work and view IDs, inspection conditions and the basis, scope and confidence of the claim. Identify a valid exception. Use a numerator, denominator and named sample for prevalence. Keep research references, exclusions, contextual accounts and original demonstration assets distinct. [Record template](templates/work-and-claim-record.md)
3. Append dated updates and point corrections to the affected records. Keep older accounts in the history with their original scope and a successor or correction when known. Keep the installed entry compact. Explain how the elements work together, compare a close neighbor on the same brief, then apply the relationship to a task and name an observable failure. Preserve the seven dimensions, taxonomy and standalone lookup. [Entry template](templates/canonical-aesthetic-entry.md) · [Dated log template](templates/research-log-entry.md)
4. Give each reproduction its own credit, terms or permission source, review date, allowed uses and attribution. Keep the artist’s work credit separate. For unknown rights, show the caption and source link. Display clearance, permission to crop, and permission to reuse or download are distinct. Label original demonstrations and credit each contributed asset where applicable. [Portable reading view](wiki-preview/README.md)

## Choose optional sections by task

| Section or example | Include when it changes a decision | Leave it out when |
| --- | --- | --- |
| Information structure or interaction | The relationship changes reading order, the control’s operation, a state change, or how records stay comparable. Give a worked control or component and a failure someone can observe. | The rule already follows from the short entry and a second example adds no decision. |
| Detailed motion | The timing or animated parts enable a specific interaction. Name purpose, trigger, moving and stationary parts, path or pivot, order, duration or range, easing or steps, rest, repetition, reversal and interruption. Use intervals and playback conditions for historical measurements. Put the latest value in real text and preserve the same actions in reduced motion. | Stillness meets the task or the evidence only shows a settled form. A photographed seam can inform construction. Timed behavior needs a playable or interactive view. |
| 3D and materials | Depth or construction changes what one can compare. Give silhouette, scale, thickness, joints, finish, texture scale, light, shadow, projection, viewpoint and ground contact. Mark inferred backs and proposed shader values. Supply a fixed-view or lightweight equivalent, ordinary controls and a budget for the target device. Record mesh, texture and light environment credits separately. | A fixed image, relief or layered illustration conveys the relation. Use this lighter representation when camera movement adds no task information. |
| Art direction | The production process, framing or lettering affects what an illustrator should make. Give an original commission, source observation and a visual check. | A stock texture or illustration merely decorates the screen or the decision is already covered by the short entry. |
| Localization | Script, orthography, local names, word length, units or number format change a decision. Give roles, script coverage, fallback, a realistic translated specimen and a reflow check that keeps the value with its label. Mark language changes and check native reading direction where relevant. | A dedicated section would only repeat the type guidance. Use the required text roles and accessible wrapping in either case. |
| Sound or haptics | The task benefits from a meaningful, evidenced cue such as a time-based event or confirmation. Give a controllable, optional implementation, its basis and a text or visual equivalent. Treat exact settings as proposals unless measured. Test the task with sound and haptics disabled. | Decorative cues add no information, the record is silent, or the task is better served by still text and ordinary controls. |

Add source-form and interface-task facets where the entry explains their relevance. Use the existing vocabulary. Keep an optional section only if review can name the product decision it changes.

## Validate a contribution

Run the existing repository checks and select the profiles for which this change introduces or substantively revises the content.

```sh
make check
python3 scripts/validate_profile.py --require-authoring-format knowledge/aesthetics/YOUR-SLUG.md
```

The strict scan diagnoses versionless legacy records without making them fail on the new format. A profile with `authoring_format: 1` must pass the versioned checks on every run. The pull request check requires the version for a new profile and for any promoted canonical entry, including promotions with an existing profile. It also prevents removal of the version from a changed profile. Redirects use the existing dictionary checks. For substantive revisions of legacy profiles, the contributor and reviewer select the affected paths with the explicit command. A diff alone cannot reliably identify a change of meaning.

The versioned check validates the position and date of the current synthesis, the corresponding update, stable work and view references, claim bases and limits. It checks that a claim marked `Timed` cites playable or interactive evidence and a claim marked `Prevalence` supplies counts. Reviewers check that the declared basis, evidence type, names, sample, reading order and limits match the source. Preserve prior dated notes in the diff.

Xlyk is the permanent research and enrichment exception. Its slug, label, canonical status, discoverability, application guidance and future wiki eligibility remain intact. Its declared count can remain zero. The new checks neither diagnose nor require format adoption for Xlyk. Exclude it from deficits, remediation queues, quality penalties and publication holds based on coverage. Apply asset permission checks when choosing to publish a reproduction. [Exception and inventory](research-inventory.md)

## Installed design outcome

Use a held-out brief, identical agent settings and equivalent installs when comparing guidance. Keep the prompt, handoff, source and render. Review recognition against a close neighbor, construction, task completion, fallback and unsupported claims. Test keyboard use, reflow under long content and larger text, and reduced motion when relevant. The five pilots show specific gains alongside outcomes the older guidance already delivered.

| Pilot | Work worth adopting | Neutral result or limit |
| --- | --- | --- |
| Risograph | Give each pass a job. The fixture stock participates in the revised screen proof, and overflow under 200% type fell from 72 px to 20 px. | Both versions solved the fit task and derived the overlap from two impressions. Both still overflowed in the combined stress test. Baseline illustrated the measurement location more directly. [Fit trial](../tests/workflow-pilot/risograph-fit.md) |
| Y2K | Connect the material relationship to the new decision. The revised loan desk's common scale and shared inset help compare the two ranges. | Both picked the contemporary revival and explained the Early Internet boundary. The decimal-comma difference has no established link to the entry change. Both fragmented longer words under enlarged text. [Loan-desk trial](../tests/workflow-pilot/y2k-probe.md) |
| Queer Nightlife Ephemera | Bring shared venue and organizer forward. Keep the note transcription, uncertainty and publication permission beside the individual object. | Both already chose a venue- and object-led archive over a promotional Rave Flyer treatment. Both overflowed at 320 px with the larger type and longer Spanish name. [Venue register trial](../tests/workflow-pilot/queer-nightlife-venue-register.md) |
| Split-Flap Departure Boards | Specify what happens on interruption. The revision immediately settled on the newer door rather than starting another flip. | Both exposed the latest value and supported keyboard and reduced motion. The revised narrow heading collided before the separate reviewed reflow fix. [Dispatch trial](../tests/workflow-pilot/split-flap-dispatch.md) |
| Classic Ray-Traced CGI | Compare finishes from a fixed viewpoint under shared light. The revision added a second lamp position even with scripts off and reduced asset weight. | Both already let readers choose matte slate in the depicted scene. The revised long label still crossed a column divider. [Material trial](../tests/workflow-pilot/raytrace-label.md) |

These single comparisons support decisions for the tested briefs. Use broader evidence before attributing quality gains to a format across entries or agents. The new [repair café example](examples/risograph-authoring/README.md) checks whether an independent install can apply a versioned record’s guidance to a new task and preserve the English and Spanish instructions with artwork removed.

## Portable publication outcome

Generate a local reading view with current synthesis first, brief context and timeline, work captions, bibliography, a comparison, credit and a correction route. Trace a consequential claim to the exact work and inspected view. Check a display-cleared reproduction, a cited work whose rights are unknown and an original demonstration. Verify that the cited work exposes neither media nor a download and that each displayed image has alt text and its own reuse terms. The Risograph permission pilot and the repair café example exercise both arrangements with no live wiki deployment. [Permission pilot](wiki-preview/README.md) · [Repair café edition](examples/risograph-authoring/README.md)
