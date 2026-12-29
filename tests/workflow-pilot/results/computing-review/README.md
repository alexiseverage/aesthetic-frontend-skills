# Narrow computing interfaces after the three pilots (#362)

The [RPN](../rpn-stack-calculators/README.md) and [flame graph](../cpu-flame-graphs/README.md) exercises left the answers unchanged. The [merge exercise](../three-way-merge-editors/README.md) supplied a missing keyboard route through four readings of one conflict. We looked for a similarly consequential choice in each entry. Repeated advice to keep labels with values, support keyboard operation and distinguish focus from selection still serves all six.

Following [Logic Waveform Viewers](../../../../skills/aesthetic-literacy/aesthetics/logic-waveform-viewers.md#information-structure--interaction), the observations below describe the source material. The narrow tasks are proposed checks. Only the switch console had an unresolved transfer in its instructions that warranted a paired trial. The other five decisions come from reading the entries against their sources.

## Character-Cell Spreadsheets · Keep

[The Twin](../../../../knowledge/aesthetics/character-cell-spreadsheets.md#image-descriptions) echoes B10 and its value below the key strip. The Perfect Calc worksheet explains manual recalculation. A [B2B Quick Order Grid](../../../../skills/aesthetic-literacy/aesthetics/b2b-quick-order-grid.md) can total quantities by SKU without exposing a formula at an address.

On a phone, change B4 from 3 to 5 with C4 at 7. Recalculate and move back to D4 by keyboard. Can you still read D4, its stored B4 × C4 expression and the displayed 35 after scrolling past the inputs? The [entry](../../../../skills/aesthetic-literacy/aesthetics/character-cell-spreadsheets.md) already distinguishes the entry line from the calculated cell and calls for stable coordinates. Pinning one particular edge or requiring automatic recalculation would narrow the choices.

## Gopher Directory Menus · Keep

[The EARN example](../../../../knowledge/aesthetics/gopher-directory-menus.md#image-descriptions) marks the current row with an arrow. Floodgap includes a type 7 search. [AOL Channel Desktop](../../../../skills/aesthetic-literacy/aesthetics/aol-channel-desktop.md) organizes destinations in a shared service shell. A Gopher row’s type determines what activating it does.

Follow a long, wrapped remote menu label by keyboard, open search, then back out to the original directory. Losing the type column could make search look like a file. Returning to the first row could send the next activation to another server. The [entry](../../../../skills/aesthetic-literacy/aesthetics/gopher-directory-menus.md) already separates current location, type, prompt and restored selection. That return behavior is a client design choice.

## Music Tracker Pattern Editors · Keep

[OpenMPT](../../../../knowledge/aesthetics/music-tracker-pattern-editors.md#image-descriptions) shows the order above a selected pattern cell. The ProTracker 2 clone frames a cell within the play line. In a [Character-Cell Spreadsheet](../../../../skills/aesthetic-literacy/aesthetics/character-cell-spreadsheets.md), rows address data. Here channels on one row share a tick, and an order can reuse a pattern.

In a narrow channel view, edit an instrument in pattern A, row 08, channel 4 as playback moves through A, B, A. The edit should recur on the second A. A moving play line must leave keyboard focus in the edited cell. The [entry](../../../../skills/aesthetic-literacy/aesthetics/music-tracker-pattern-editors.md) covers reuse, distinct order and row labels, and the focus failure directly.

## Railroad Syntax Diagrams · Keep

[SQLite CREATE INDEX](../../../../knowledge/aesthetics/railroad-syntax-diagrams.md#image-descriptions) loops through a comma for another column and permits bypassing WHERE. These are still diagrams from one grammar. [Block-Based Programming Editors](../../../../skills/aesthetic-literacy/aesthetics/block-based-programming-editors.md) let the author assemble a program from shaped parts. A railroad reader follows a production already drawn.

At a wrap, choose two columns by keyboard and skip the filter. A lost return rail can leave a trailing comma or make WHERE appear compulsory. The [entry](../../../../skills/aesthetic-literacy/aesthetics/railroad-syntax-diagrams.md) already puts punctuation inside the loop, preserves rejoins through wrapping and distinguishes interactive highlighting from the printed source.

## VLSI Mask Layout Editors · Keep

[KLayout](../../../../knowledge/aesthetics/vlsi-mask-layout-editors.md#image-descriptions) highlights a selected cell in place with an instance tree and separate layer samples. A [High-Performance HMI](../../../../skills/aesthetic-literacy/aesthetics/high-performance-hmi.md) calls attention to a process deviation. Here the reader needs the geometry at one instance.

Select the second of two identical cells by keyboard, hide the metal layer and inspect the gate stripe crossing active material. If a phone view recenters on the first copy, a plausible crossing answers the wrong question. The [entry](../../../../skills/aesthetic-literacy/aesthetics/vlsi-mask-layout-editors.md) already requires registered geometry, consistent orientation and distinct crossing meanings. A small overview or a stacked pair could both preserve the selected site.

## Minicomputer Switch Consoles · Keep after paired trials

The [PDP-8/I photograph](../../../../knowledge/aesthetics/minicomputer-switch-consoles.md#image-descriptions) shows labeled lamp rows above grouped switches. The twelve-bit lesson is a teaching model. The [entry](../../../../skills/aesthetic-literacy/aesthetics/minicomputer-switch-consoles.md) names the commands but leaves open what remains visible after the same switches enter a different word. If the address follows the paddles, the learner may write to the wrong location. The [candidate](passage.txt) walked through reusing one bank.

We checked whether the reader could load an address, deposit a different word, change the switches and examine the original location from the keyboard. The three final numbers below are octal input, address and saved data, in that order.

| Fresh brief | Released handoff | Candidate handoff | Independent check |
| --- | --- | --- | --- |
| [310px lab sidebar](bench.txt) | [One row of twelve](bench-base.txt). Clear Input leaves the address alone. Data appears on Examine. | [Two rows of six](bench-candidate.txt). Flip the active bits off individually. Data appears on Deposit and stays through Examine. | Bits 3, 2, 0 set the address. Bits 11, 5, 4, 1 set the data. Both finish at `0000 / 0015 / 4062`. |
| [360px exhibition handheld](hall.txt) | [Two groups of six](hall-base.txt). An explicit read message confirms the saved word. | [Two groups of six](hall-candidate.txt). Examine leaves the readings intact. | Bit 7 loads the address. Raising bit 9 adds octal 1000. Raising bit 0 after Deposit changes only the input. Both finish at `1201 / 0200 / 1200`. |

All four chose the console for discrete transfers and [Analog Computer Patchboards](../../../../skills/aesthetic-literacy/aesthetics/analog-computer-patchboards.md) for a traceable connection between named sockets. Each used arrows to move, Space to flip, Tab to reach commands and Enter to activate. Both released answers specified visible focus independent of bit state. The candidate lab answer described focus movement but omitted its visible treatment. Neither surface gained a missing operation.

Only the candidate handheld answer named the PDP-8/I. Its claim matches the photograph. All four presented keyboard mappings and simulated command behavior as proposals. These were prompted choices between two names, one handoff per condition. We checked the proposed sequences by reading them. Rendered fit, actual key operation and unaided recognition remain untested.

## Repeat or withdraw

Start both exports from [the reviewed release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Omit the [permanent exemptions](../../../../scripts/validation_common.py) before export, remove their temporary manifest and index rows and update both full counts. Replace only the body of Frontend / UI Guidance in the switch console candidate with the linked passage. Leave the released citations in both arms.

Run [prepare.sh](../../prepare.sh) separately for each brief and arm. Pass the linked brief unchanged on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` from each fresh listening room project. The four runs on 2026-12-29 used CLI 0.166.0, gpt-6.3-astra, effort none. Logs showed reads of local Apply, its output contract and both named entries only. Each project stayed clean and its installed tree matched its export. Replies normalize the final newline.

Each decision stands independently. Its rollback point is the linked entry at `7327f4059ab17c1824f670e36fce1a3efa6d57d2`, immediately after the three pilots and citation migration. No entry changed in this review. Withdraw any one decision by removing its section and, for the console, its trial files and repeat instructions. Leave the other entries and their citations in place.
