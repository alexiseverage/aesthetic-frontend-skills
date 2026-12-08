---
slug: rpn-stack-calculators
label: RPN Stack Calculators
first_researched: "2026-11-30"
last_updated: "2026-11-30"
source: directly inspected software, diagrams, and archival artifacts
image_count: 11
evidence_level: standard
new_aesthetic: false
aliases: ["Visible-stack postfix calculators"]
---

# RPN Stack Calculators

## Scope and classification

A visible ordered stack exposes operands before an operation. Enter pushes a value, swap changes operand order, and subtraction replaces two inputs with one result.

## Source / Evidence Links

The [artifact ledger](rpn-stack-calculators/media-ledger.json) identifies the inspected work, source, version and observations for each example.

## Direct Media Audit

11 qualifying independent works. Free42 and Plus42 captures showing program or plot screens and the single-result SigiCalc view excluded. Examples span hardware manuals and software. Two-line, four-level and expandable stacks all occur.

## Dimension Synthesis

**Palette.** Differentiate the current entry and active level from stored values. An operator key can carry the strongest accent. See HP 48G series Quick Start, util.farm scientific calculator, Steven Li RPN toolbox. Moderate confidence in this interpretation.

**Type.** Right-align tabular numerals and label levels using letters or numbers consistently. See HP 48G series Quick Start, HP 50g vector example, rpCalc desktop. The sampled artifacts support this reading.

**Texture.** Use an inset stack display above tactile or flat operation keys. A terminal buffer is another documented surface. This is application guidance inferred from the documented operation. Moderate confidence in this interpretation.

**Shape.** Give each visible level a persistent row. Push and binary operators change the rows' contents. See HP 48G series Quick Start, rpCalc desktop, EBTCalc stack inspector. The sampled artifacts support this reading.

**Motion.** Recompute on command and preserve the other operands. Explain insufficient depth without disturbing the stack. See HP 48G series Quick Start, util.farm scientific calculator, GNU Emacs Calc stack tutorial. Moderate confidence in this interpretation.

**Spatial.** Show both operands at once. The keyboard, stack display and optional history have distinct jobs. See HP 48G series Quick Start, HP 50g vector example, rpCalc desktop. The sampled artifacts support this reading.

**Cultural markers.** Order matters for subtraction: Y minus X leaves its result in X. See HP 48G series Quick Start, HP 50g vector example, rpCalc desktop. The sampled artifacts support this reading.

## Image Descriptions

- **HP 48G series Quick Start.** Page 16 shows how successive ENTER operations move earlier objects up the numbered display above a separate row of soft-key legends. [Original](https://literature.hpcalc.org/official/hp48gseries-qsg-en.pdf#page=16)
- **HP 50g vector example.** Page 8-1 gives adjacent screen states with numeric and symbolic vectors sharing aligned stack levels. One entry can occupy more than a single number. [Original](https://literature.hpcalc.org/official/hp50g-um-en.pdf)
- **rpCalc desktop.** Four right-aligned LCD rows sit above the keys. The bottom value is enlarged and x<>y sits in the operation bank. [Original](https://rpcalc.bellz.org/calc.png)
- **EBTCalc stack inspector.** Four decimal-aligned numbers appear in one column; the open context menu distinguishes copying the selected item from the entire stack. [Original](https://terrell.info/artwork/ebtcalc_electron/right_click_stack.png)
- **Calc98 Arithmetic Stack.** A separate dialog indexes ten editable levels from 0 at the top. The stack can be managed independently of the ordinary keypad. [Original](https://www.calculator.org/images/calc/CalcHelp/stack.gif)
- **util.farm scientific calculator.** Keyboard entry of 7, ENTER, 3 puts 7 in Y above the larger active 3 in X. A second panel separates stored levels from live digit entry. [Original](https://rpn.util.farm/)
- **Steven Li RPN toolbox.** An empty stack occupies the large pane above a separate digit entry line. Swap, dup, drop and a wide ENTER key form a shared row beside the numeric keypad. [Original](https://stevenli-phoenix.github.io/toolbox/rpn.html)
- **PCalc RPN mode.** Manual figure 30 shows 1973 in Y and 42 in X. Depth appears on the left and a blue column groups the operators with ENTER. [Original](https://s3.amazonaws.com/tlasystems/PCalc-Manual.pdf)
- **CalcuCrvFit scientific calculator.** Four strips labeled T Z Y X remain visible even when empty. Their pale cells sit above scientific keys and a wide red Enter key. [Original](https://johnsiosapp.support/wp-content/uploads/2019/12/calcucrvfituserguide-v-4-1.pdf)
- **GNU Emacs Calc stack tutorial.** The documented buffer displays numbered levels with a period marking the active end below. Addition collapses two numbered rows to one. [Original](https://www.math.utah.edu/docs/info/calc_3.html)
- **BSD dc full-stack command.** Entering 500, 80 and 12 and printing the full stack emitted 12, 80, 500 on separate lines. Subtracting and printing emitted 68 and 500, newest first. [Original](https://man.freebsd.org/cgi/man.cgi?query=dc)

## Analysis

A scrolling history tape holds past events rather than available operands. A single numeric display cannot communicate the visible-stack variant alone. Order matters for subtraction: Y minus X leaves its result in X.

## Connections

Push stock and cut lengths, swap their order, and subtract at a workshop bench. See the [canonical entry](../../skills/aesthetic-literacy/aesthetics/rpn-stack-calculators.md) for related systems and implementation guidance.

## Research Updates

2026-11-30 — Initial corpus and application study. Examples span hardware manuals and software. Two-line, four-level and expandable stacks all occur.
