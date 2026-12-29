# RPN Stack Calculators pilot (#359)

**Keep the [installed wording](../../../../skills/aesthetic-literacy/aesthetics/rpn-stack-calculators.md).** The release explains what Swap does but leaves readers to work out the intermediate display. The [proposed exercise](proposal.txt) supplies a two-row example and keeps history out of the working area. It made the fixed labels explicit in both replies. Neither brief exposed an incorrect decision that the exercise repaired.

## What changed on each surface

| Fresh Apply brief | Released installation | Candidate installation |
| --- | --- | --- |
| [Projectionist’s phone](reel.txt) | [Two persistent rows above the keys](reel-base.txt). Rejected a large number plus a tape because past events cannot establish current order. | [Same decision at 320 px](reel-candidate.txt). Specified stationary labels and independent history scrolling. |
| [Print worksheet and phone drawer](docket.txt) | [Switched the lower panel between keypad and history](docket-base.txt). Both operands remained visible during yesterday’s review. | [Pinned the pair above tabs](docket-candidate.txt). Added H and Esc for review and return. The tape still supplies no operands. |

Both versions differentiated pending entry from active X, aligned tabular figures and separated keyboard focus from the active row. Both mapped Enter to push, S to Swap and minus to Subtract. The extra history shortcuts are a proposed convenience on one surface. Both versions already supported keyboard calculation and kept the live pair visible.

For an initially empty stack, each answer gave the following states. Each subtraction consumes its pair. The two branches start independently.

| Surface | Start (Y, X) | Subtract → X | After Swap (Y, X) | Then Subtract → X |
| --- | --- | --- | --- | --- |
| Film | 840, 125 | 715 | 125, 840 | −715 |
| Print | 960, 85 | 875 | 85, 960 | −875 |

All four warned that another subtraction requires two values and preserved the sole result. The second brief used different quantities to test transfer. No answer claimed the shortcuts, layout or sample values came from the [historical evidence](../../../../knowledge/aesthetics/rpn-stack-calculators.md). These were prompted interaction notes, one run per condition. The prompts explicitly raised the tape decision. The trial did not measure unaided recognition, render either layout or test a working keyboard.

## Repeat or withdraw

Start both exports from [the reviewed release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Omit the [permanent exemptions](../../../../scripts/validation_common.py) before export and filter their rows from the temporary manifest and index, updating full counts. In the candidate replace only the body of Frontend / UI Guidance in the RPN entry with [the proposal](proposal.txt). The two exports differed only there. Keep the same starting fixture and run [prepare.sh](../../prepare.sh) in a fresh directory for each brief and arm.

On 2026-12-29, each project received its linked brief on stdin via `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` (CLI 0.166.0, gpt-6.3-astra, effort none). Each log showed only the installed Apply skill and RPN entry being read. All installed trees still matched their exports and all four Git working trees stayed clean. Saved replies normalize the final newline.

No package change to roll back. Revert the #359 evidence commit to withdraw this record. Keep the independent research citation migration intact.
