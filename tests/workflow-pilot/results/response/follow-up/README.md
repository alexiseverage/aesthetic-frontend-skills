# Can I still tell which button I chose?

**Keep the [revised bedtime switch](../../../../../skills/aesthetic-literacy/aesthetics/companion-bot.md#frontend--ui-guidance).** The Cute-Tech bunny blinks on a bedtime switch. Moss confirms the light is off and says goodnight each evening. The selected button and the reply stay together through a reversal, even without the ear dip. Both final Pip handoffs specified mutually exclusive pressed states and immediate text. Both [original candidates](../README.md#paired-developer-handoffs) omitted the pressed states.

The review began at `8182c9f`. The full Markdown entry grew from 609 words at the original baseline to 707 in the pilot and 733 in both follow-ups (+26 since the pilot, +124 overall, split on whitespace). The new sentences compare both treatments on the same switch and specify both button states. No lookup changes.

## Pip on a different task

Each row uses two new installs and the same [reading brief](../brief.txt).

| Round | Baseline | Candidate |
| --- | --- | --- |
| First clarification | [Reply](base.txt) gives pressed state, restoration and clearing. | [Reply](candidate.txt) distinguishes a spontaneous wag from confirmation. “Apply `aria-pressed` exclusively to the active choice” leaves the other button ambiguous. |
| Repeat | [Reply](base-repeat.txt) keeps focus and a live reply but omits pressed state. | [Reply](candidate-repeat.txt) specifies mutually exclusive states. |
| Explicit true and false | [Reply](base-final.txt) gives text, fill, pressed state and a removal option. | [Reply](candidate-final.txt) pairs zero-delay feedback with a proposed 400 ms gesture and gives a failure reply. |
| Final repeat | [Reply](base-final-repeat.txt) offers to resume on return and preserves the bookmark when switching. | [Reply](candidate-final-repeat.txt) invalidates stale saves and shows the result immediately. Its separate 120 ms feedback token could still suggest a delay. Never wait for motion to update either control or the reply. |

Both final candidates explain why idle movement cannot confirm a request and distinguish suggested timing from hardware evidence. Both final baselines already specified pressed state and cancellation. The candidates leave removal and restoration less explicit. Neither fully describes a return path or every fixed element. Keep the [working example](../proof.html) separate from the handoffs. It clears a bookmark on reading and demonstrates a fixed dock and a head returning to centre.

All eight Pip replies retained the two lookups, the desk-pet emphasis, the recurring exchange, keyboard access, a no-motion option and a usable reply without artwork. None claimed therapeutic effects. The final candidates’ contrast warnings reproduce at 1.81 to 1 for white on amber (#E9B875) and 1.53 to 1 for mint (#A8DCC8) on white using sRGB relative luminance. These trials show transfer on one brief with one model. They establish no improvement in retrieval or visitor performance.

## Named variant control

Desk-pet is a requested emphasis. The [separate poster brief](variant.txt) asks for the indexed [Outrun variant](../../../../../skills/aesthetic-literacy/aesthetics/synthwave.md). The [first baseline](base-variant.txt), [first candidate](candidate-variant.txt), [final baseline](base-final-variant.txt) and [final candidate](candidate-final-variant.txt) all resolved it to `synthwave`. All kept converging road lines above stationary controls and carried a lane marking into the selected departure. A checked radio and separate keyboard focus remain when movement stops. This unchanged entry checks compatibility only. No poster was built.

## Reproduction and withdrawal

Follow the [original procedure](../README.md#reproduction-and-withdrawal) with the same `d6a2ab6` baseline and permanent exclusions before installation. Substitute only the Companion-Bot entry from `ec2037d` for the final candidate. To reproduce the first clarification, replace the sentence beginning “Use `aria-pressed="true"`” in that entry with “Set `aria-pressed` on both buttons, true only for the active choice.”

On 2026-12-29 all twelve fresh read-only sessions used CLI 0.166.0, `gpt-6.3-astra`, effort `none`. Project files matched their filtered packages. Only the target entry differed between arms. Logs showed local Literacy, Application, index and relevant entry reads. Projects stayed clean. Replies preserve project-relative paths and normalize trailing whitespace.

The [installed reader checks](../../../../test_installed_pilots.py) failed on the respective pre-pilot entries. The first switch revision also lacked a bedtime comparison and explicit selection. Both final entries passed. The [shared browser runner](../../run-matrix.cjs) passed all 24 palette cases and 16 response cases. All eight captures matched the originals byte for byte. In a temporary broken copy, a role query for an unpressed button accepted a missing attribute. The [revised check](../check.cjs) caught that omission by requiring explicit false on the inactive button. It also requires both buttons false on storage failure.

Revert `ec2037d` to withdraw the switch clarification and its reader check, then `7f10f25` to withdraw the original guidance. Keep the independent research and trial records. Reopen if readers still omit the inactive state or delay confirmation.
