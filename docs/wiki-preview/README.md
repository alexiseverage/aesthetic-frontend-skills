# Risograph wiki preview

From the repository root, run:

```bash
python3 scripts/render_risograph_preview.py /tmp/risograph-preview.html
```

Open the generated HTML file in a browser. The single file carries its styling and two permitted media assets. It needs no site, account, dependencies, script execution or network access to read. Publisher records, permission sources and GitHub corrections require a connection when followed.

To build a second reading view from the same ledger, supply a profile and edition with `--profile` and `--edition`. The [authoring example](../examples/risograph-authoring/README.md) demonstrates a distinct claim, another view of a work, and a new original diagram. Asset references remain local and their declared hashes are checked before embedding.

The [research profile](../../knowledge/aesthetics/risograph.md) provides the current synthesis, claim wording and dated research updates. The [media ledger](../../knowledge/aesthetics/risograph/media-ledger.json) provides stable print and view IDs, dimensions and original publisher URLs. [Publication records](../../knowledge/aesthetics/risograph/publication-preview.json) add the reader captions, credits, dates, context, facets and display decisions. The equipment photograph and diagram contribute no works to the audited print corpus.

## Permission decisions

| Example | Decision | What the reader gets |
|---|---|---|
| *Pencils* and *Face* | Separate terms for image reuse unconfirmed as of 2026-12-08. | Credit, caption, exact view ID, viewing cue and publisher link. The build omits the research ledger’s CDN links and every media or download element for these works. |
| *Inside of Risograph* by Tapiruss | CC BY-SA 4.0 grant verified 2026-12-08 from the [pinned Commons file record](https://commons.wikimedia.org/w/index.php?title=File:Inside_of_Risograph.jpg&oldid=1294016209). | An attributed 720 × 960 copy, resized and re-encoded from the complete 3,024 × 4,032 photograph. See the [license](https://creativecommons.org/licenses/by-sa/4.0/) for reuse, including attribution, notice of changes and compatible licensing for shared adaptations. The preview identifies the photograph separately from the depicted machine. |
| *Mailer closure proof* | Original diagram for this pilot, offered under the [repository MIT License](../../LICENSE). | Navy impression, pink impression and their composite with alt text and written description. The download and license accompany the reading view. The composite is a screen proof of the proposed closure guide. A physical press test would be needed to learn how those tones actually print. |

The archived permission page documents the exact Commons file. The SHA-256 of the original downloaded JPEG was `7e467f54ab0b45808d2355326e42dc733cf3655390237696fa533a2d299868bd`. The publication record pins the bytes of the copy actually shown by the preview. The Commons photograph retains its own terms alongside the MIT-licensed repository files.

To repeat the automated checks, run `python3 -m pytest tests/test_risograph_preview.py -q`. Start at [the parent issue](https://github.com/alexiseverage/aesthetic-frontend-skills/issues/147) for project scope or use **Open a sourced correction** at the bottom of the preview to report a specific work, view or claim.

## Verification

Chrome loaded the file offline and decoded both approved images. Keyboard navigation reached the research claim, the publisher record and the original diagram download. The link-only records exposed no embedded media or download, and loading the page issued no remote requests. At 320 CSS pixels, the page fit at default and 200% text sizes. Automated Axe checks found no violations under the tested WCAG 2.0 and 2.1 A and AA tags.
