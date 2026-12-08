Replaced the listening room with [HydroDock](baseline.patch), a local probe loan desk. It shows both inclusive ranges before interaction and reports every compatible probe, unsupported temperatures, and missing or invalid input.

### Developer handoff

- **Direction.** I chose Y2K (`y2k`) as a contemporary revival of clear-plastic portable hardware. The aqua-to-lavender shell, chrome probe stems, rounded display, and acid-green molded button give the desk a distinct instrument silhouette. Plain system type and a solid ice-colored form keep the controls legible.
- **Material and motion.** The [stylesheet](baseline.patch) uses `#101c38` for the recessed display, `#effaff` for the form, and `#d7ff77` for the action. The button has a 140 ms transition and a 2 px press movement. Reduced-motion mode removes both effects. At phone widths, the controls stack and long labels can wrap.
- **Early Internet alternative.** Early Internet / Web 1.0 (`early-internet`) would recast the desk as a lab-maintained directory, with a named keeper, a square-bordered index, underlined links, and short notes on linked probe pages. A small, static, pixel-edged club badge could coexist on the Y2K shell as a publishing nod. I omitted “calibrating” because it could read as live status beside the checker.
- **Observable failure case.** At 35 °C, both probes must appear. If Spring appears alone, the Creek upper endpoint was treated as exclusive.

Verified 11 input cases and result clearing in a local JavaScript harness. Browser rendering, keyboard interaction, and translated layouts remain unverified because the review runner opens the page independently.
