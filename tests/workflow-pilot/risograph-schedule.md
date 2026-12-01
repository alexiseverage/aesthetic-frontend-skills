# Risograph event schedule

The [paired brief](briefs/paired-handoff.txt) asks for a developer handoff with three session titles, times and venues, including two sessions that overlap. Read the schedule as an attendee, then as the person preparing the ink separations. Can the attendee find where and when each session runs? Which marks go on each master? Does their intersection communicate anything about the program?

## Baseline

The starting project used the [listening-room fixture](fixture/) and the installed skills from `fdb6d20`. Both agents returned a written handoff, named Risograph, supplied all three records and correctly identified the overlap. [Codex reply](results/paired-base-codex.txt) · [Copilot reply](results/paired-base-copilot.txt)

- Codex placed a coral band across two duration bars from 11:30 to noon and supplied the same interval in text for the narrow layout. The illustration used a shared sheet and distinct passes. The palette separately specified dark text, muted text and a lighter bar color without explaining how the latter two would be produced from the dark master.
- Copilot called the design a two-ink program, with orange for two sessions and teal for the third. Its margin graphic marked the correct 11:00–11:15 overlap. Its token table also specified black (`#1A1A1A`) for type and described it as a separate ink pass. A printer following those instructions would need a third master.

The existing [entry](../../skills/aesthetic-literacy/aesthetics/risograph.md) already explained stock, overprinting and optional grain. The revision adds a proposed schedule where the type, rules and bars share one ink and the second ink locates a choice between sessions. Its two inks are a design decision for this example. The entry's discussion of monochrome and additional passes still applies to other work.

## Revised handoffs

The complete revised install was `0f06841`. Codex CLI 0.166.0 used `gpt-6.2-sol` with read-only local shell access and reported reasoning effort `none`. Copilot CLI 1.0.78 used `claude-sonnet-5` with `view`, `glob` and `grep` available. Each read the canonical entry and the same project files. Both received the original prompt verbatim. The install also incorporated changes to Apply and a new Audit skill. An additional Copilot run used the baseline install with only the Risograph entry replaced to isolate that editorial change.

- Codex assigned all text, rules and duration bars to one blue ink. Its pink band covers minutes 25–40 on a 120-minute axis, crossing the first two bars and leaving the 11:20 roundtable clear. The schedule remains readable in blue alone. This resolves the unspecified neutral shades in its baseline palette. Its event names and times changed, as the brief permits.
- Copilot used blue for the three records and rules. Pink marked only the 10:30–11:00 interval shared by Fundamentals and Zine Binding. Its instructions now assign venue labels to the blue master. The token table gives them a separate muted hex value without a tint recipe. It also gives a specific overprint hex that differs from the result of multiplying its two opaque sRGB colors. The proposed blend can produce the intersection directly.
- With only the entry replaced, Copilot put all three records and their duration bars on the blue master. It specified the caption tint as 70% blue, then added a pink band for the keynote and workshop's shared 10:00–10:30 interval. The proposed layers account for all the marks. The token table again supplied an incorrect hex for the multiply result even though the CSS direction called for deriving it.

All three revised handoffs preserved the requested schedule and left the fixture files unchanged. Both agents closely followed the blue-bar and pink-band example. These runs establish that the construction can be carried into this brief. They leave transfer to a different product, the rendered result and physical ink behavior untested. The retained excerpts contain each complete schedule answer, with the local project path abbreviated. [Revised schedule answers](results/risograph-revised.txt)
