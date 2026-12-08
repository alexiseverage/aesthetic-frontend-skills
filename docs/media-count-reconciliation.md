# Media count reconciliation

Reviewed 2026-12-08 against [audit revision 5be22c3](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/5be22c30c3ad4587174b5c0bd388a52b2a5424da). All four discrepancies came from separately identified works sharing a PDF page. The checker already accepts a work locator in `media_item`. Adding locators reconciles the ledgers with the profiles under the existing counting rule.

| Profile | Baseline declared | Baseline checker | Reconciled checker | Reconciled qualifying media |
| --- | ---: | ---: | ---: | --- |
| [Early Desktop Calling](../knowledge/aesthetics/early-desktop-calling.md) | 13 | 11 | 13 | 12 publication artifacts, 1 still |
| [Kigumi Timber Joinery](../knowledge/aesthetics/kigumi-timber-joinery.md) | 23 | 10 | 23 | 23 artifacts |
| [Otherworld Domestic](../knowledge/aesthetics/otherworld-domestic.md) | 30 | 28 | 30 | 18 publication artifacts, 9 stills, 3 videos |
| [Wax Crayon Frottage](../knowledge/aesthetics/wax-crayon-frottage.md) | 26 | 23 | 26 | 26 artifacts |

## Replay the counts

From the repository root, use a checkout whose Git history contains the audit revision. The three lines for each profile show its historical declaration, historical checker result, and current checker result. The command reads the original files from Git. It runs offline with Python's standard library.

```sh
baseline=5be22c30c3ad4587174b5c0bd388a52b2a5424da
for slug in early-desktop-calling kigumi-timber-joinery otherworld-domestic wax-crayon-frottage; do
  profile="knowledge/aesthetics/$slug"
  ledger="$profile/media-ledger.json"
  printf '\n%s\n' "$slug"
  git show "$baseline:$profile.md" | sed -n 's/^image_count: /baseline declared: /p'
  git show "$baseline:$ledger" | python3 scripts/audit_media.py /dev/stdin |
    sed -n 's/.*"qualifying_unique_artifacts": \([0-9]*\),/baseline checker: \1/p'
  python3 scripts/audit_media.py "$ledger" |
    sed -n 's/.*"qualifying_unique_artifacts": \([0-9]*\),/reconciled checker: \1/p'
done
```

The [checker](../scripts/audit_media.py) also reports duplicate groups and excluded records. Run `python3 -m pytest tests/test_media_count_reconciliation.py -q` to check the current ledgers.

## How to identify a work

Use the source's title, caption, maker, accession number, or named diagram row alongside the inspected page and region. When a PDF page contains several works, use `#page=N` plus a `media_item` that a reader can use to find the complete item again. For an unlabeled reproduction, give its page position and identify the subject. Store an extensionless PDF's `media_mime` as `application/pdf` so the checker recognizes page numbers. The checker drops positioning parameters such as `viewrect` from the identity comparison because a viewer can use multiple rectangles for the same work.

Use one `artifact_id` for each underlying work. For a confirmed repeat, cite the inspected view, use the same `artifact_id`, and link the `duplicate_of` record. Keep unresolved identities out of the total pending review, and keep useful contextual views available as evidence. When a profile has only Markdown, assess the linked works and their documented inspections on those merits. A missing JSON ledger leaves the count unavailable to this checker.

The cases below use one-based PDF page numbers. Printed page labels are included where they differ.

## Early Desktop Calling

| Source and inspected view | Disposition |
| --- | --- |
| Impress August 1997, PDF p. 3 (printed p. 348). `net2phone-1997` is the left screenshot with a phone handset and numeric pad. `vocaltec-archive-duplicate` is the central Internet Phone screen. `netmeeting-1997` is the wider Microsoft window with two video panes at right. | Net2Phone and Microsoft NetMeeting are separately identified products and count individually. The VocalTec screen stays contextual to the Internet Phone product family. The visible captions now locate the three works from the page link. |
| *PC World* June 1997, PDF p. 178 (printed p. 170). `freetel-101` is the wide FreeTel Personal Edition screen at the top with two dark chat panes. `netspeak-webphone` is NetSpeak WebPhone Full 3.0 at left, a narrow green handset-style keypad. | Both separately captioned products count. |
| *Macworld* January 1997, PDF p. 72 (printed p. 68). `thirdplanet-digiphone` is Third Planet DigiPhone 1.0 at upper right, with a narrow level meter beside the call controls. `vocaltec-mac-context` is VocalTec Internet Phone 3.0.1 at lower left, with a colorful call figure and directory. | DigiPhone counts. The VocalTec Mac release stays available for comparison with other editions, with no additional count. |

Impress and *PC World* each recover one work. The *Macworld* grouping mixed two products but already contributed one qualifying work. The two contextual VocalTec records document visibly different releases. The study counts the product family once through `vocaltec-internet-phone` and leaves exact cross-release interface identity open. [Impress, p. 3](https://iwparchives.jp/wp-content/themes/twentytwelve/bn/pdf/im199708-346-denwa.pdf#page=3), [*PC World*, p. 178](https://vintageapple.org/pcworld/pdf/PC_World_9706_June_1997.pdf#page=178), [*Macworld*, p. 72](https://vintageapple.org/macworld/pdf/MacWorld_9701_January_1997.pdf#page=72).

## Kigumi Timber Joinery

Table 1 reproduces 11 named joints in independent diagram rows. Count one per named joint and keep the exploded, plan, and component views within each row together. The page grouping previously counted the whole table once. [Itatahine and Komiyama, *Parametric Library of Japanese Joinery*, PDF p. 3, printed p. 2432](https://www.proceedings.com/content/080/080513-0296open.pdf#page=3).

| Ledger record | Inspected diagram in Table 1 |
| --- | --- |
| `catalog-juuji` | Juuji Mechigai Tsugi, cross-shaped tenon and mortise |
| `catalog-katasage` | Katasage Ari, half-dovetail connection |
| `catalog-kanawa` | Kanawa Tsugi, long stepped splice with a loose key |
| `catalog-okkake` | Okkake Daisen Tsugi, raked scarf with overlapping members |
| `catalog-shiho` | Shiho Kama Tsugi, upright with four-faced gooseneck |
| `catalog-ari` | Ari Tsugi, short central half-lapped dovetail |
| `catalog-koshikake` | Koshikake Kama Tsugi, stepped shoulder and returning hook |
| `catalog-shiribasami` | Shiribasami Tsugi, plan and separated scarf members |
| `catalog-daimochi` | Daimochi Tsugi, opposing stub projections in an oblique scarf |
| `catalog-sumikiri` | Sumikiri Isuka Tsugi, diagonal half-scarf shown in plan and perspective |
| `catalog-kainokuchi` | Kai-no-kuchi Tsugi, cut end profiles of round timbers |

Four photographs show different specimens on the same exhibition leaflet. Each specimen counts once. The page grouping previously counted one. The national museum's standalone leaflet reproduces the same four views on its second page. [Takenaka press packet, PDF p. 7](https://www.dougukan.jp/wp-content/uploads/2021/09/fin_kigumi_tokyoPR.pdf#page=7), [National Museum of Nature and Science leaflet, PDF p. 2](https://www.kahaku.go.jp/event/2021/10kigumi/images/kigumi2021.pdf#page=2).

| Ledger record | Inspected photograph |
| --- | --- |
| `museum-three-beam-corner` | Upper right, descending upright over two rails that meet at a corner |
| `museum-t-joint` | Middle right, pale perpendicular beam, long side mortise, and loose cylindrical pin |
| `museum-double-rail` | Lower right of the photograph strip, two rails approach opposite faces of an upright |
| `museum-kintai-bridge` | Large left image, repeated layered rails and bracing in the Kintai Bridge model |

The table recovers ten works and the leaflet recovers three. The eight qualifying records outside those pages account for the rest of the 23.

## Otherworld Domestic

The two shared pages contribute four counted identities. Credits and composition establish the split, including where one artist worked from another's design. The two lower paintings on PDF p. 21 remain a single companion study under this profile's counting scope. Credits come from the educational compilation. [PDF p. 21, printed p. 20](https://archive.org/download/the-unofficial-art-of-coraline_202311/The%20Unofficial%20Art%20of%20Coraline.pdf#page=21), [PDF p. 25, printed p. 24](https://archive.org/download/the-unofficial-art-of-coraline_202311/The%20Unofficial%20Art%20of%20Coraline.pdf#page=25).

| Ledger record | Inspected view |
| --- | --- |
| `schuhler-piano` | PDF p. 21, top. Andy Schuhler places a red grand piano, records, and a seated pianist in the foreground of the room. |
| `uesugi-room-pair` | PDF p. 21, bottom. Tadahiro Uesugi compares the gray office and boxes with the orange floor, purple upright piano, and blue chairs of the alternate living room. |
| `klassen-basement` | PDF p. 25, upper left. Jon Klassen's two seated figures face a tea table beneath hanging objects in low olive light. |
| `appelhans-basement` | PDF p. 25, lower left. Chris Appelhans leads a yellow-coated figure through shadowed posts toward an orange-lit sofa. |

The Riddell interior family portrait (`riddell-family`, PDF p. 11) and title-page figure (`riddell-title`, p. 5) reuse the same head, coat, boots, and foreground steps. They count once. The cover (`riddell-cover`, p. 1) changes the arm and key and adds a cat and color, so it stays grouped conservatively as a related edition treatment. The right-hand rain-house reproduction on compilation p. 16 (`art-rain-house-duplicate`) also stays grouped with `uesugi-rain-house`. Its dark branches, house frontage, red umbrella, and pale stairway match the composition described in the original AWN inspection. The current review reopened the compilation reproduction. The earlier record supplies the AWN image inspection because the direct image URL returned an access error. [Bloomsbury illustrated preview](https://api.pageplace.de/preview/DT0400.9781526634665_A40754289/preview-9781526634665_A40754289.pdf), [rain-house reproduction, PDF p. 16](https://archive.org/download/the-unofficial-art-of-coraline_202311/The%20Unofficial%20Art%20of%20Coraline.pdf#page=16), [AWN interview and artwork credits](https://www.awn.com/animationworld/tadahiro-uesugi-talks-coraline-design).

## Wax Crayon Frottage

The Pelikan guide gives four individually composed wax-crayon examples on printed p. 50 within PDF p. 26. The four panels and their accompanying technique notes show separate works, recovering three. The two house images on facing p. 51 show stages of a different exercise and remain outside the counted group. [Pelikan, *Teaching Art in Practice*, PDF p. 26](https://www.pelikan.com/images/PelikanMX/Descargables/teaching-art-in-practice.pdf#page=26).

| Ledger record | Inspected panel on printed p. 50 |
| --- | --- |
| `pelikan-lattice` | Upper right, black submarine over a rubbed blue metal-lattice background |
| `pelikan-gold` | Middle right, yellow coins and dark bags against a lightly rubbed background |
| `pelikan-leaves` | Lower left, colorful overlapping leaf veins on visible paper |
| `pelikan-river` | Lower right, river landscape with different rubbed textures dividing the terrain |
