---
name: aesthetic-audit
license: MIT
description: >
  Audit how faithfully an existing interface expresses a named aesthetic.
  Use for a fidelity review of a page, component, screenshot, or project source,
  including a repeat review after selected fixes. Return a brief report with
  successful cues and prioritized numbered findings.
---

# Aesthetic Audit

Start with the aesthetic and surfaces the user named. Carry forward any chosen variant,
emphasis, and scope from an earlier conversation. A user who already knows their
direction can come straight here.

## Establish the reference and inspect the surface

1. Look up the requested name in the installed `aesthetic-literacy/references/aesthetic-index.md`.
   Follow aliases or redirects to the canonical entry in `aesthetic-literacy/aesthetics/<slug>.md`.
   For a named variant use its parent entry and documented emphasis. Read the entry's
   defining cues and component guidance in light of the purpose of the surface.
   If the catalog is unavailable, ask for the relevant entry or the companion literacy
   skill. If the target or surface is ambiguous, ask for the missing detail.
2. Inspect the requested page or components and the theme rules that affect them.
   Use an available render or supplied screenshot to check appearance. Record the
   viewport and states actually inspected. Read source when available for precise
   locations, token use, and behavior.
3. Anchor each judgment in the available evidence. In a source-only review,
   distinguish what a rule declares from how you expect it to look. Identify the
   render or interaction needed to settle material uncertainties. With a screenshot
   alone, refer to visible regions and states. If the user has supplied neither
   project access nor visual evidence, request the relevant files or screenshot.

For a requested deeper recognition review, compare the same state with and without identifying artwork and names. Isolate a working group and its result. Name a cue that could transfer to another task and distinguish it from a close neighbor. Restore the original view. Mark unavailable comparisons unverified.

## Return the report

Give the report in chat. Keep it brief enough for the user to select a finding by number.

- **Scope and evidence.** Name the canonical aesthetic, any chosen variant or emphasis,
  the reviewed surfaces, and what you actually inspected.
- **Successful cues.** Cite concrete places where the design expresses the entry.
  Account for intentional restraint, especially on functional controls.
- **Findings.** Number distinct changes in priority order, starting with the drift
  that most affects recognition or use of the surface. For each, name the location,
  describe the observed trait, identify the relevant cue from the canonical entry,
  and give a specific action. Explain uncertainty where it affects the recommendation.
  If the evidence supports the implementation, say there are zero recommended fixes.
- **On a repeat audit**, retrieve the original report first. Ask for it if unavailable before assigning statuses. Keep the original numbers and mark each finding resolved,
  still present, partly resolved, or unverified with current evidence. Give any new
  finding a new number.

Leave the implementation untouched. If the user requests a Markdown copy, save the
same report with its numbering at the requested path or a sensible project-local
`aesthetic-audit.md`. If writing is unavailable, return copyable Markdown in chat.
A follow-up request to implement selected findings belongs to `aesthetic-application`;
carry their numbers, locations, target aesthetic, chosen variant or emphasis, and
original scope to Apply. Use the original report as the reference on a repeat review.

## Outrun station selector example

A screenshot shows Synthwave’s converging road grid under the station names. No playback or keyboard behavior was inspected.

1. The active station uses color alone. Add a persistent lane marker beside its name.
2. Bright lines cross the small frequency labels. Stop the lines at the label backing.

“Fix only 2” goes to Apply. On a new screenshot showing clear backing but no active station, report **1 unverified** and **2 resolved**. Leave the first finding open. A later screenshot of the selected state can settle it.
