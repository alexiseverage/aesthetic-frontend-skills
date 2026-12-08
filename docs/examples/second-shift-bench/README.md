# Second Shift repair bench

This original example applies the [Grunge Typography entry](../../../skills/aesthetic-literacy/aesthetics/grunge-typography.md) to a fictional repair night. Use the [local booking page](index.html) to hold a simulated 6:10 pm bench for small household appliances and find the check-in door.

Venezky’s [*Speak* no. 4](../../../knowledge/aesthetics/grunge-typography.md#speak-no-4) gives a short title and the copy beneath it different jobs. Here the raised serif O and stretched H distinguish the display title, while the schedule, address and confirmation read in ordinary text. Turning off the pink field leaves the displaced glyphs and the same task. A Punk Zine direction on the same brief could build its hierarchy from volunteers’ clipped contributions and hand-assembled notices. The fixture uses original system type and CSS with no source artwork.

## Replay

With Playwright resolvable on the Node module path and Chrome installed, run `node docs/examples/second-shift-bench/check.cjs`. The check uses an offline temporary browser profile. It selects and submits by keyboard at 1200 px and at 320 px with longer text, 200% root size, forced colors and reduced motion. It also checks the available times and desk fallback with scripts disabled. An empty or wrong confirmation, missing focus outline, or page-wide horizontal overflow fails the check.

This exercise verifies one application. The session state is in the page only. It uses no communication, storage or real reservations.
