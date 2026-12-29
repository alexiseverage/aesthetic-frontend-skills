# Reading a show announcement (#315)

Started at `fd65eaf72fec25dc18b8155741c9a1cd0dcc6efd`. Revert the #315
review commit to withdraw the profile, disposition and reader test together.
The installed entry and the November ledger remain unchanged.

## Decision on 2026-12-29

Lead the [profile](../knowledge/aesthetics/fairground-carnival-poster-art.md)
with a question a reader can answer from two sheets. Does the footer
describe the feat or give a date? Compare Diavolo and Wells, then follow
the [claim sources](../knowledge/aesthetics/fairground-carnival-poster-art.md#claims)
to separate visible placement from printing practice. Keep July’s five
references as history. Withdraw its bands for lack of a coded sample.

Reopened five whole images and their catalogue records. The Wells image
and item API returned 403 at the single-item endpoints. Sheffield’s IIIF
image and manifest supplied both views. The Thurston photograph identifies
an exception to illustrated spectacle. It cannot establish a one-ink print
run. Bathe’s photograph shows a place name, leaving both the posting location
and attachment method open. The Henry Ford documents a practice that could
explain a strip. Seek posting records and comparable impressions before
attributing a particular strip or treating roughness as a printing choice.

The media audit reproduced 31 stills from 37 November records after four
duplicates and two quality exclusions. No additions, retained images or
generated examples. The sample favors one US printer. Reopen broader
geographic claims with independent collections and check permissions
separately before reproducing any example.

## Verification

The reader test failed on the original profile and passed with the new
record. Run strict validation with `--require-authoring-format`, check the
`--editorial` inventory disposition, run `make check` and list local skills
with `skills add . -l --full-depth`.

Follow the [pilot](current-synthesis-301.md) for the starting revision and
the #315 revision. After applying the research exclusions, restrict both
Literacy exports to this one entry and its manifest and index rows. Install
with `tests/workflow-pilot/prepare.sh` into separate projects. The entry
bytes and both lookup rows matched, with zero installed word change.
This checks content and lookup only.
