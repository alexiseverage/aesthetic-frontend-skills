# Did Pip save my page? (#325)

The [follow-up comparison](follow-up/README.md) tests the final guidance, including both toggle states and a separate named variant control. The original trial follows.

Keep the [Companion-Bot / Pet-Bot revision](../../../../skills/aesthetic-literacy/aesthetics/companion-bot.md#frontend--ui-guidance) in `7f10f25`. In two pairs the candidate explained why a movement alone cannot confirm a request and separated documented device behavior from proposed browser timing. Both baselines already handled a quick reversal. The complete Markdown entry grew from 609 to 707 whitespace-delimited words (+98). The seven dimensions and lookup metadata stay intact.

## Where a gesture falls short

Compare drawings one and three on [pp. 8–9 of Yukai Engineering’s Qoobo guide](https://qoobo.info/assets/images/qoobo_torisetsu.pdf#page=5). Both have a curved arrow by the tail. Only one has a hand over the cushion. The captions describe a response to stroking and an occasional spontaneous wag. [Sony’s ERS-1000 guide](https://helpguide.sony.net/aibo/ers1000/v1/en/contents/TP0001970101.html) lists Stop in the Tricks rows. A person can interrupt a trick there. Other devices can miss a repeat or require a wait, as the [research comparison](../../../../knowledge/aesthetics/companion-bot.md#current-synthesis--2026-12-29) explains.

Rechecked the manual spread at 1250 × 625 and the Sony table on 2026-12-29. These records document intended behavior. They supply no measured latency, browser gesture, evidence of trust or therapeutic outcome. Reference rights unconfirmed. Link only. The [original drawing](pip.svg), fictional text and captures here are AFS contributors’ work under the [repository license](../../../../LICENSE). No device imagery enters the study or ships in the skill.

## Paired developer handoffs

The [brief](brief.txt) moves from the installed bedtime light example to a web reading ritual. A visitor can start reading or ask Pip to save a page. We repeated because the first baseline already allowed cancellation and preserved the latest result.

| Pair | Baseline | Candidate |
| --- | --- | --- |
| First | [Handoff](base.txt) turns Pip toward a book and waits for a successful save. It suggests restoring and clearing the bookmark. | [Handoff](candidate.txt) connects a stroke, an idle wag and an interruptible trick to the limit of movement as confirmation. It identifies the ear dip as a browser suggestion and directs the ear differently for each action. |
| Fresh repeat | [Handoff](base-repeat.txt) raises or lowers the ears and cancels stale replies. | [Handoff](candidate-repeat.txt) keeps the evidence boundary and a persistent reply, with a turn toward the book or a settled pose by the bookmark. It leaves out the idle example. |

All four resolved “social robot companion” to `companion-bot` and “cute tech” to `cute-tech`, carried desk-pet as an emphasis, and distinguished the recurring exchange from a friendly toy silhouette alone. All kept both choices available, keyboard focus visible, save confirmation conditional and the reply usable without the artwork or motion. None claimed medical effects or measured hardware timing. The first candidate’s contrast warning for #F0BE81 on white reproduces at 1.70 to 1.

Both baseline answers specified `aria-pressed`. Neither candidate did. Neither fully specified what stays fixed or the return path in the new task. The first candidate’s 120 ms feedback token and repeat’s 150 ms token could be misread as delays. Keep the installed instruction to show the result immediately. The study below keeps the separate selection indicator and treats only the gesture as timed. No demonstrated improvement in retrieval, cancellation, or visitor performance. This is one brief and one model.

## Manual study and aesthetic audit

[Open the working study](proof.html) with [Pip](pip.svg) alongside. This is a manual implementation for feasibility, separate from all four generated answers. The first keyboard test found no pressed choice in the shell. It passed with the text controls. The motion check then failed on the missing drawing. The finished implementation adds one head turn to the fixed body.

1. Choose “Read together by the window”. The browser clears any bookmark and shows the pressed choice and Pip’s reply. Only then does the head tilt left nine degrees and return to centre. The proposed complete gesture takes 400 ms with ease-in-out easing.
2. Choose “Keep my place until tomorrow” partway through. Cancel the old turn. On local save success the new pressed choice and page number appear immediately. The head tilts right and returns. The dock, controls and reply anchor stay put. Nothing writes to the status at animation end. On failure there is no saved confirmation or success gesture.
3. Reload to see the bookmark welcome. Reading clears it again. This is one fixed page in a browser with local storage available. There is no account, cross-device sync or guaranteed persistence. Either disabling motion or losing the picture leaves the same controls and text.

**Audit of the desk-pet emphasis.** On the [320 px phone](turn.png), the inclined head joins a small dock on a windowsill. The short fabric ears and dark display can also read as Cute-Tech. On the [1080 px desktop](saved.png), the head rests upright again. The saved page remains beside the reading task and the dark selected button has a separate rust focus outline. On the [320 px phone with doubled type, blocked art and reduced motion](fallback.png), both labels wrap whole words. The shaped hardware is lost, but the same named companion still answers and recalls the page. Replace those replies with a generic bounce and the relationship disappears.

**Finding 1, resolved.** In the first narrow render the left ear nearly touched the moon. Moving the moon outward restored a gap at the deepest left tilt. No remaining recommended fixes in the inspected states.

Run `node check.cjs` here with `@playwright/test` on the module path and matching Chromium installed. The [browser check](check.cjs) used a temporary profile with Chromium sandboxing. All 16 combinations passed at 320 and 1080 px wide, 800 px high, ordinary and doubled root type, SVG allowed or blocked, each with default or reduced motion.

- Tab and Enter start reading. When motion is available the check pauses halfway through the left tilt. Tab and Space reverse it. The old animation must be cancelled and the reply already correct halfway through the opposite turn and after natural settlement. Shift+Tab and Enter return to reading. Reduced and missing-art cases require no animation.
- Checks include fixed positions, transform at rest, one pressed choice, focus outline and button height, reply content, [word breaks, local collisions and horizontal overflow](../check-layout.cjs). The desktop run also exercised a running reversal by click without seeking, enabling reduced motion partway through a turn, bookmark reload and clearing, and denied storage. No screen-reader speech, touch device or cross-browser trial.

## Reproduction and withdrawal

Start at `d6a2ab6e711f10fe58a9efd1fd1c59a4971d503f`. For each arm and repeat export a fresh skills package following the [specimen protocol](../specimen/README.md#reproduction-and-withdrawal). Apply the [permanent exclusions](../../../../scripts/validation_common.py) before installation. Omit those entry paths, filter out the corresponding local index rows and manifest records, and recalculate the temporary full-entry counts. Substitute only `skills/aesthetic-literacy/aesthetics/companion-bot.md` from `7f10f25` for the candidate. Leave the shipped lookup files alone.

Run [prepare.sh](../../prepare.sh) on each package into an independent new project. Remove the three starter files there and commit their removal. In each empty project feed the same brief to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -`. Keep replies, logs, research and study files outside the projects. Only trailing whitespace is normalized in the saved replies.

All four distinct sessions on 2026-12-29 reported CLI 0.166.0, `gpt-6.3-astra`, effort `none`. The command logs show project Literacy, Application, relevant index searches and both entries, without global skill or research reads. Each installed file matched its eligible package, only the target entry differed between arms and every project stayed clean. Strict dictionary, explicit v1 profile, research reader and generated artifact checks passed. Full repository checks and skills discovery belong to the integration batch.

To withdraw the full guidance change, revert `ec2037d` first and then `7f10f25`. Retain the independent [#295 evidence](../../../../docs/companion-bot-research-295.md) and this trial record. Reopen if readers delay confirmation for the gesture, lose selection without movement, or treat the proposed interruption policy as a device guarantee.
