# Reading the current evidence first (#301)

Work started at `b901257`. After #291, the pilot landed locally in
`d38be24` on `178e294`. Revert `d38be24` to withdraw the three profiles,
their review decisions and reader checks together. This leaves the copy
repairs intact. The comparison below isolates the pilot after integrating #292.

## How to read the studies

Start with the relationship and its strongest qualification. Follow the
linked example to the work, then use the view ID in the claims table to
distinguish observations from interpretations. The full November audit
follows. The July tables remain under Research History with a link to
the correction. All three July passes lacked an inspected sample and
trait numerators. None of the later audits supplies frequency coding for
those tables. The bands are withdrawn in all three cases.

| Study | What changed for a reader | What would reopen the question |
|---|---|---|
| [Bauhaus](../knowledge/aesthetics/bauhaus.md) | Follow a band from Breuer’s chair to Stölzl’s fabric. Lindig’s vase tests the limits of a rectilinear rule. Bayer’s anniversary poster comes later. | Compare buildings across sites or inspect stage footage before extending the workshop account to those media. |
| [Vaporwave](../knowledge/aesthetics/vaporwave.md) | Compare fruit and a hotel suite on release covers with a camera crossing a laptop screen. The 35 works include videos. | For a broader motion claim, inspect playback by other artists. Verify separate visual and recording rights before any reuse. |
| [Glassmorphism](../knowledge/aesthetics/glassmorphism.md) | Trace Romankiewicz’s leaves or Albert’s arc across a sheet. The browser proposal carries a separate test for readability. | Test deployed products under varying imagery, keyboard input and disabled effects before claiming usable contrast or typical behavior. |

## Evidence reconciliation

A consistency check against the dated November Markdown records reproduced
these counts. This was a targeted synthesis review. Only the selected images
were inspected afresh, at the original study resolutions. No new media entered
the samples. No reference files, generated art or thumbnails were published.

- Bauhaus had 38 views. Group the three Dell service records and the two
  Feininger portfolio views, then exclude the Singer chair and AIC 150588
  to recover 33 stills. Reopened V&A images 2006AU9915, 2019LJ4045 and 2008BT2723.
- Vaporwave had 32 covers and three artist videos. Reopened VW04 and VW23
  and checked their release credits. The artist page and channel metadata
  confirm attribution. The watch page was unavailable to the text reader.
  The sequence comes from the dated VW33 playback record alone.
- Glassmorphism had 34 views. Group the two running project variants and
  exclude the two recorded boundaries for 28 stills and three interactive
  sites. Reopened Dribbble 15291610 and 24889824 and Hype4’s naming account.
  The slider comparison comes from November’s interaction.

## Checks

Compared `2fc38cd` with `1234aa2`. Export `skills/` with `git archive`,
adding a `:(exclude)skills/aesthetic-literacy/aesthetics/SLUG.md` pathspec
for each slug in `validation_common.RESEARCH_EXEMPTIONS`. Run
`sh tests/workflow-pilot/prepare.sh EXPORT NEW_PROJECT` for each export.
Under installed Literacy, omit exempt stems before reading `aesthetics/*.md`.
In `references/`, filter manifest `entries` by slug and retain index lines
starting with `| ` only when their lowercase text contains no exempt slug.
Compare the remaining file names and bytes, ordered JSON records and ordered
table lines. Skip catalog totals. All 498 canonical files and three redirects
matched, as did the records and table lines. This check measures installed
content and lookup, with no claim of a change in agent behavior.

The inventory reports a documented limitation and a reopening condition
for each pilot. Explicit strict v1 validation passed for all three.
Local discovery found Application, Audit and Literacy. The repository
check passed, including generated files and the three new reader tests.
