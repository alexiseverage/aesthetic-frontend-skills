# What changed for readers and designers (#329)

The [review](https://github.com/alexiseverage/aesthetic-frontend-skills/issues/289) covered **73 distinct entries**. A reader can now check the evidence behind 12 revised research accounts and 46 updated syntheses. Five of 15 shared-prose trials changed installed guidance. Ten left it alone. **Lotto still needs research.** Its two traceable designs cannot verify the inherited count of 20.

## Catalog comparison

Run the [editorial inventory](research-inventory.md#editorial-review-for-289) at both commits. Xlyk and PROBNAYA are permanently excluded before selection, inspection, counting, comparison and decisions. Use only the eligible rows and paths for comparisons.

```sh
python3 scripts/research_inventory.py --editorial --revision 1d0000a89db8485698b84c9e6506c3d5fd7572b4 > reviewed.json
python3 scripts/research_inventory.py --editorial --revision e0c6d657aa6014304440cdb5a1fbce6864d246c1 > released.json
```

The first working revision matched the reviewed one. Through [#339](https://github.com/alexiseverage/aesthetic-frontend-skills/pull/339) the same 498 eligible canonical entries retained their order, names, aliases, families and evidence levels. Both inventories have three redirects, 47 limited profiles and 175 checked ledgers.

- The 12 research, 46 synthesis and 15 shared-prose sets are disjoint. Six repaired slugs belong to research and one to synthesis. Their 80 decisions therefore cover 73 slugs. Two discovery additions outside those sets bring the reach to 75. The applied trials reuse four of the 73 plus the Cassette Futurism comparator.
- Of 63 changed research profiles, 58 changed disposition and five supported shared-prose edits. Documented limitations rose from 145 to 202. The 12 original research cases now have limits, as do 45 of 46 synthesis cases. Lotto moved from synthesis to research, leaving one active research case. The 149 rights reviews, 73 no-further-action records and 73 entries without a review kept those statuses. No permission to reproduce follows from inspection.
- Only 16 installed entries changed. Seven had copy repairs, five had shared-prose changes, two further entries changed after applied trials and two others changed only for discovery. The tables track overlapping edits in order. All word counts include metadata and split the entire installed Markdown on whitespace.

## Copy repairs

The [first pair](copy-repairs-291.md) and [remaining five](copy-repairs-292.md) each retained one comparison, the purpose of the CSS palette variants, readable surfaces and motion alternatives. Each row lost one duplicate comparison, one stray CSS passage and one punctuation error. Six also lost seven broken dimension insertions apiece. The counts for **malformed, duplicate, CSS and punctuation** went from **42 / 7 / 7 / 7** to **35 / 5 / 5 / 5** after #291, then **0 / 0 / 0 / 0** after #292 and stayed there through release.

| Slug and repair record | Words at repair | Preserved distinction |
| --- | ---: | --- |
| [cassette-futurism](copy-repairs-291.md) | 945 → 923 | Equipment versus urban or industrial controls. Synthesis overlap, no malformed dimensions. |
| [space-western](copy-repairs-291.md) | 1,042 → 801 | Travel and service stops. Research overlap, later dispatch trial. |
| [chibi-mecha](copy-repairs-292.md) | 1,036 → 801 | Compressed proportions. Research overlap. |
| [cute-tech](copy-repairs-292.md) | 1,030 → 802 | Plush and vinyl, distinct from a companion role. Research overlap. |
| [nanopunk](copy-repairs-292.md) | 1,016 → 781 | Programmable matter and ambiguous scale. Research overlap. |
| [post-apocalyptic-scavenged-tech](copy-repairs-292.md) | 1,022 → 784 | Bolt-on modules and patch welding. Research overlap. |
| [uncanny-android](copy-repairs-292.md) | 1,040 → 807 | Near-human silhouette with exposed mechanisms. Research overlap. |

To undo the first pair (#291), withdraw the later Space Western guidance first, then revert `59fc0e7`. To undo the remaining five repairs (#292), revert `506ef68`.

## Research decisions

Each link leads to the decision, inspected works, exclusions, checks and rollback. All twelve moved from research to **documented limitation** with standard evidence retained. Numbers compare declared works, including any retained records. Treat replacements separately from additions. The eight ten-work claims in devices and speculative worlds lacked traceable July inspections. The replacement studies stand on their own. A second view or playback segment adds detail to its work without adding another work.

| Slug and evidence | Works | What the evidence supports | Remaining question and reopening condition |
| --- | ---: | --- | --- |
| [chibi-mecha](chibi-mecha-research-293.md) | 10 → 30 | The degree of compression varies. Tracks can replace legs. | Two makers supply 28 toys. Pair other miniatures with illustrations and material records before generalizing proportions or gloss. |
| [cute-tech](cute-tech-research-294.md) | 10 → 30 | A face may move off the lens in use or disappear altogether. | A grip changes during the cue. Seek paired working views and uncut accepted and missed inputs before attributing gaze. |
| [companion-bot](companion-bot-research-295.md) | 10 → 30 | The same wag can be spontaneous or responsive. | Edited demonstrations leave latency unclear. Record missed and interrupted commands through rest across makers. |
| [uncanny-android](uncanny-android-research-296.md) | 10 → 30 | EVA’s sampled expression stays in one view. A cut separates the Detroit faces. | Compare uncut encounters with edits and collect viewer ratings before inferring discomfort or a typical pause. |
| [nanopunk](nanopunk-research-297.md) | 10 → 33 | More units leave NanoHive’s target. Division is unseen. | One gallery supplies 22 works. Seek independent sequences showing what remains after contact stops. |
| [post-apocalyptic-scavenged-tech](scavenged-tech-research-298.md) | 10 → 30 | Tape holds a strap together. Simulated dirt and reused armor alone cannot establish failure. | Both taped packs share a game. Seek damage under a binding or independent maker testimony. |
| [space-western](space-western-research-299.md) | 10 → 30 | The same craft can be read through service space, approach or cockpit. | 24 works share one franchise. Seek other productions and continuous journeys. The later dispatch trial tests transfer only. |
| [dieselpunk](dieselpunk-research-300.md) | 10 → 31 | Compare invented supports and weapons with period machinery. Fasteners cross genres. | Warlord supplies 27 works. Add independent civilian comparisons and load-bearing movement. Resolve the conflicting tank names before inclusion. |
| [steampunk](steampunk-research-302.md) | 19 → 31 | A gauge survives a change of trunk and finish. Red alone cannot identify enamel. | The total retains the original 19. Seek builds beyond the clocks and Oxford group, coating records and three independent start-to-rest demonstrations. |
| [cottagecore](cottagecore-research-304.md) | 22 → 56 | Both bright and muted textiles show making. The 34 community works complement 22 prior vocabulary records. | One network and different lighting limit the comparison. Seek matched stages in other communities and credit for the basket views. |
| [kidcore](kidcore-research-306.md) | 10 → 35 | Collecting and counting can each organize play. Keep the original ten leads separate. | Eight sheets share an account. Compare the same pieces worn and played with, with and without captions, across makers. |
| [casino](casino-research-308.md) | 20 → 34 | A sign separates house name from offer. A plaque keeps venue and value visible. | Three clips fail to show a reward trigger. Seek operator sets, masked venue tests and uninterrupted input through outcome before revising reward guidance. |

The research alone changed zero installed words. Chibi Mecha’s palette and eyes, the Cute-Tech connection tile, working controls for Steampunk and Casino’s reward cue remain separate design questions. Require a comparable brief and evidence of a better decision before publication.

## Synthesis decisions

All 46 revised leads place the current evidence before history. The 44 legacy percentage signals remain visible at both revisions because the dated material survives. The reviews withdrew unsupported frequencies from current use. German Expressionist Horror and Harvest Market Chalkboard had no such headings. Comparing a few consequential views cannot reconstruct a missing denominator.

Each slug links to its evidence. The adjacent review links record the starting point, decisions, checks and rollback. All rows except Lotto now document a limitation. Synthesis itself changed zero installed words.

| Profile | Review | What to look for | What would reopen it |
| --- | --- | --- | --- |
| [bauhaus](../knowledge/aesthetics/bauhaus.md) | [301](current-synthesis-301.md) | Bands in furniture and cloth, a rounded vase among 33 works. | Buildings across sites or stage footage to test transfer. |
| [vaporwave](../knowledge/aesthetics/vaporwave.md) | [301](current-synthesis-301.md) | The crossing camera comes from recorded playback, separate from the covers. | Other artists’ playback and separate audiovisual permissions. |
| [glassmorphism](../knowledge/aesthetics/glassmorphism.md) | [301](current-synthesis-301.md) | Trace a leaf across a layer. Browser blur is a proposal. | Test deployed products with varied backgrounds, keyboard and effects disabled. |
| [balletcore](../knowledge/aesthetics/balletcore.md) | [303](current-synthesis-303.md) | Fitted wraps and a loose jumper both layer. | Self-identified looks and moving studio sequences beyond retail stills. |
| [barbiecore](../knowledge/aesthetics/barbiecore.md) | [303](current-synthesis-303.md) | A high hem directs attention to boots. | Styling independent of product promotion. |
| [coastal-grandmother](../knowledge/aesthetics/coastal-grandmother.md) | [303](current-synthesis-303.md) | A bowl in use says more than neutral upholstery. | Homes beyond upscale retail and a dated original naming post. |
| [dark-academia](../knowledge/aesthetics/dark-academia.md) | [305](current-synthesis-305.md) | Shared lists make study visible. | Dated community examples beyond 13 Commons records. |
| [gorpcore](../knowledge/aesthetics/gorpcore.md) | [305](current-synthesis-305.md) | Removable legs and working pockets carry across settings. | Wearers in different cities beyond two makers’ 31 of 32 items. |
| [maximalism](../knowledge/aesthetics/maximalism.md) | [305](current-synthesis-305.md) | A repeated band organizes unlike patterns. | Other collections and interiors beyond 22 works from one show. |
| [ai-slop-synthetic-corporate-art](../knowledge/aesthetics/ai-slop-synthetic-corporate-art.md) | [307](current-synthesis-307.md) | Trace the craft claim and the repost separately. | Independent production files and playback beyond a 12-post concentration. |
| [clowncore](../knowledge/aesthetics/clowncore.md) | [307](current-synthesis-307.md) | Compare the painted expression and collar with practitioners’ accounts. | Performance, photographer credits and accounts beyond Dazed. |
| [dreamcore-weirdcore](../knowledge/aesthetics/dreamcore-weirdcore.md) | [307](current-synthesis-307.md) | Keep the pool, bowl and attributed label distinct. | More dated community sources and artist confirmation of title and material. |
| [frutiger-aero](../knowledge/aesthetics/frutiger-aero.md) | [309](current-synthesis-309.md) | Light singles out objects. Two sources show the same window. | Other archives or period interaction beyond recent reflow. |
| [glitch](../knowledge/aesthetics/glitch.md) | [309](current-synthesis-309.md) | The sequence reverses direction. Accounts describe different processes. | Independent datamoshing playback beyond Stearns’s three animations. |
| [skeuomorphism](../knowledge/aesthetics/skeuomorphism.md) | [309](current-synthesis-309.md) | Distinguish reproduced controls from a calculator performing a sum. | Original software or other mobile tools to test responses. |
| [synthwave](../knowledge/aesthetics/synthwave.md) | [309](current-synthesis-309.md) | A windshield view can omit the grid. Travel requires playback. | Independent scenes beyond driving and the dominant artist. |
| [claymorphism](../knowledge/aesthetics/claymorphism.md) | [310](current-synthesis-310.md) | Shading gives volume even against charcoal. | Operating products to test press states beyond mockups. |
| [neumorphism](../knowledge/aesthetics/neumorphism.md) | [310](current-synthesis-310.md) | Relief can reverse or stay raised. | Keyboard selection beyond the recorded settled states. |
| [cybersigilism](../knowledge/aesthetics/cybersigilism.md) | [310](current-synthesis-310.md) | Compare open spaces and retain disagreement on revival. | Separate artist, wearer and photographer credits beyond upload names. |
| [scandi-noir](../knowledge/aesthetics/scandi-noir.md) | [310](current-synthesis-310.md) | Obstruction can coexist with daylight. | Episode sequences beyond distributor promotion. |
| [solarpunk](../knowledge/aesthetics/solarpunk.md) | [310](current-synthesis-310.md) | The collective explains the canopy’s function. | Project records and independent publishers beyond magazine examples. |
| [art-deco](../knowledge/aesthetics/art-deco.md) | [311](current-synthesis-311.md) | Compare a dress repeat and skyline shelving. Naming followed the exhibition. | Local building accounts beyond Europe and the US. |
| [art-nouveau](../knowledge/aesthetics/art-nouveau.md) | [311](current-synthesis-311.md) | Straight basket lines can frame the bowl. | Regional comparisons and rooms beyond the V&A concentration. |
| [arts-and-crafts](../knowledge/aesthetics/arts-and-crafts.md) | [311](current-synthesis-311.md) | The ticket record corrects a woodcut inference to process engraving. | Workshops outside the Morris circle and firmer chair attribution. |
| [vienna-secession](../knowledge/aesthetics/vienna-secession.md) | [311](current-synthesis-311.md) | Concentrated detail and open fields. Distinguish print and exhibition dates. | More exhibitors and period building records beyond the dominant credits. |
| [atomic-age](../knowledge/aesthetics/atomic-age.md) | [312](current-synthesis-312.md) | RCA stages a screen without an atom symbol. | Household accounts and continuous operation beyond displays. |
| [brutalism](../knowledge/aesthetics/brutalism.md) | [312](current-synthesis-312.md) | Separate frame, panels and brick from later web interpretations. | Alteration records and dated website examples. |
| [streamline-moderne](../knowledge/aesthetics/streamline-moderne.md) | [312](current-synthesis-312.md) | Compare depicted speed with the edges and finishes of objects. | Finish records and independent performance evidence. |
| [swiss-international](../knowledge/aesthetics/swiss-international.md) | [312](current-synthesis-312.md) | Alignment joins roles and names inside arcs. | Reading order beyond two designers and the poster format. |
| [chinoiserie](../knowledge/aesthetics/chinoiserie.md) | [313](current-synthesis-313.md) | Distinguish export and imitation in isolated and joined scenes. | Chinese workshop accounts beyond European collecting histories. |
| [gothic-revival](../knowledge/aesthetics/gothic-revival.md) | [313](current-synthesis-313.md) | Mixed sources and replacement upholstery qualify the attribution. | Commission records and buildings beyond Britain. |
| [german-expressionist-horror](../knowledge/aesthetics/german-expressionist-horror.md) | [313](current-synthesis-313.md) | Separate distorted scenery from publicity lettering. | Three independently sourced works with documented restorations for pace. |
| [1990s-minimalism](../knowledge/aesthetics/1990s-minimalism.md) | [314](current-synthesis-314.md) | An isolated strap or warm color can carry restraint. | Complete layouts, labels and packaging for typography. |
| [new-wave-typography](../knowledge/aesthetics/new-wave-typography.md) | [314](current-synthesis-314.md) | Diagonals predate the label. Separate printing methods from teaching. | Early naming records and additional Cranbrook work. |
| [wabi-sabi-slow-living](../knowledge/aesthetics/wabi-sabi-slow-living.md) | [314](current-synthesis-314.md) | Compare deliberate design and mending, retail advice and hosting. | Treatment records for seams and documented gatherings. |
| [fairground-carnival-poster-art](../knowledge/aesthetics/fairground-carnival-poster-art.md) | [315](current-synthesis-315.md) | A footer can name a feat or announce a date. | Posting records and other impressions before inferring printing practice. |
| [anime-mecha-realism](../knowledge/aesthetics/anime-mecha-realism.md) | [316](current-synthesis-316.md) | Pilot and shield give different scale references. | Other productions and continuous joint movement. |
| [apple-core-tech](../knowledge/aesthetics/apple-core-tech.md) | [316](current-synthesis-316.md) | Corrected casing views show the docked side. | Locate AP16’s finish and verify operation in playback. |
| [biomechanical](../knowledge/aesthetics/biomechanical.md) | [316](current-synthesis-316.md) | Compare repeated segments with linked wheel forms. | Other practitioners and self-identified biopunk comparisons. |
| [cassette-futurism](../knowledge/aesthetics/cassette-futurism.md) | [317](current-synthesis-317.md) | Distinguish implied cartridge removal from real control grouping. | Other productions and a recorded loading sequence. |
| [cyberpunk](../knowledge/aesthetics/cyberpunk.md) | [317](current-synthesis-317.md) | A bright lobby and a garage coexist in one game. | Earlier works and independent games and communities. |
| [mecha-kaiju](../knowledge/aesthetics/mecha-kaiju.md) | [317](current-synthesis-317.md) | Bulk survives without a familiar scale reference. | Continuous shots from other productions to establish speed. |
| [board-game-box-art](../knowledge/aesthetics/board-game-box-art.md) | [319](current-synthesis-319.md) | Small product details can move to the spine. | Physical boxes for reading distance and finish. |
| [harvest-market-chalkboard](../knowledge/aesthetics/harvest-market-chalkboard.md) | [319](current-synthesis-319.md) | Link price and unit to the goods. | Dated changes in stock beyond a single studio’s nine works. |
| [lotto](../knowledge/aesthetics/lotto.md) | [319](current-synthesis-319.md) | **Research open.** Two Wisconsin designs show words before scratching. Each covered and revealed pair represents one work. | Recover June’s list or build a multi-issuer sample meeting the ten-work floor and aiming for 30. Reassess count and evidence level together. |
| [tiki-polynesian-pop](../knowledge/aesthetics/tiki-polynesian-pop.md) | [319](current-synthesis-319.md) | Distinguish venue promotion, photographic dates and critique. | Attributed Pasifika perspectives, period menus and photographer identification. |

## Shared prose

Nine passages totaling 362 words appeared in each of 15 entries. Six totaling 159 words still match across all 15. The useful result is the ability to identify a person, room, edition, scene or specimen without relying on an image. Repeated cautions about sources, targets and states remain useful in a standalone install.

The links in the table open the actual prompts. See the paired replies, patches and passage decisions in [#318](../tests/workflow-pilot/results/shared-prose/README.md), [#320](../tests/workflow-pilot/results/software-web/README.md), [#321](../tests/workflow-pilot/results/lifestyle-fantasy/README.md) and [#322](../tests/workflow-pilot/results/shared-prose/collections/README.md). Second reviewers agreed on the AIM grouping gain and its first omission, and on the three gains and two unchanged costume entries in #322.

| Slug and brief | Decision | Installed words at this step | Reason or condition for another trial |
| --- | --- | ---: | --- |
| [aim-classic-instant-messenger](../tests/workflow-pilot/results/shared-prose/aim.txt) | Revise | 1,489 → 1,503 | Indent wrapped status with its buddy. The repeat restored explicit draft retention and announcements. |
| [aol-channel-desktop](../tests/workflow-pilot/results/software-web/aol.txt) | Keep | 1,412 | Channel paths already distinguished events. The candidate omitted focus return. |
| [cubicle-era-groupware](../tests/workflow-pilot/results/software-web/office.txt) | Keep | 1,409 | The preview already identified the kit. Both candidates left its state after saving unclear. |
| [flash-portal-vernacular](../tests/workflow-pilot/results/software-web/portal.txt) | Keep | 1,412 | The extra pre-vote credit disappeared on repeat. The baseline named the recipient. |
| [psychonaut-vault-web](../tests/workflow-pilot/results/software-web/vault.txt) | Keep | 1,457 | The repeat already tied a record ID to its byline. |
| [fairycore](../tests/workflow-pilot/results/shared-prose/fairy.txt) | Revise | 1,411 → 1,429 | Join the stem to the room heading, tying both details to their owner. Only one pair tested this. |
| [ivy-league-prep](../tests/workflow-pilot/results/lifestyle-fantasy/ivy.txt) | Keep | 1,324 | Added rules left the take and duration equally identifiable. |
| [mermaidcore](../tests/workflow-pilot/results/lifestyle-fantasy/mermaid.txt) | Defer | 1,400 | Candidates left selection after failure implicit. Reopen if ribs intrude on wrapped text. |
| [palm-beach-prep](../tests/workflow-pilot/results/lifestyle-fantasy/palm.txt) | Defer | 1,367 | Cropping could hide a motif scale. Retest if an actual narrow layout loses detail or writing space. |
| [princesscore](../tests/workflow-pilot/results/lifestyle-fantasy/princess.txt) | Keep | 1,380 | Moving folds brought no clearer selection. Neither reply established playable offline storage. |
| [dungeon-synth](../tests/workflow-pilot/results/shared-prose/collections/dungeon.txt) | Revise | 1,387 → 1,400 | A horizontal spine heads its tracks. Keep confirmation and the other edition’s missing track explicit. |
| [new-age-dolphin-fantasy](../tests/workflow-pilot/results/shared-prose/collections/dolphin.txt) | Revise | 1,454 → 1,471 | A waterline anchors the schedule. Preserve the focus instruction missed in the handoff. |
| [piratecore](../tests/workflow-pilot/results/shared-prose/collections/pirate.txt) | Defer | 1,357 | The sash added no reliable gain and one reply added a join step. Retest if a wrapped roster loses the duty. |
| [vampire-goth](../tests/workflow-pilot/results/shared-prose/collections/vampire.txt) | Keep | 1,363 | Both kept the language beneath the title. Narrowing the margins in order added no decision. |
| [wunderkammer](../tests/workflow-pilot/results/shared-prose/collections/cabinet.txt) | Revise | 1,371 → 1,385 | Repeat number and title on the provenance slip. Check return position and reordered plates. |

For the seven keeps and three deferrals, installed change was zero. Reopen a keep when an actual brief loses selection, ownership or context. Offline playback and announcement speech remain unverified. To withdraw a revision, restore the affected #318 entry from `b901257` or reverse only the affected #322 paragraph from `35a41b0`. Preserve later evidence, metadata and specimen work.

## Applied guidance and discovery

All four applied changes were retained after review. The linked records preserve the prompts, outputs, source limits and checks. Fresh isolated installs used the same settings per pair. Repeats test whether a choice recurs on one brief with one model. Hand-built browser examples test feasibility separately. They cover narrow and desktop screens, enlarged labels, keyboard focus, local collisions, reduced motion, missing art and settled state where applicable. They establish neither a recognition rate nor faster task completion.

- **[Dispatch prompt](../tests/workflow-pilot/results/dispatch/brief.txt) · [#323 evidence](../tests/workflow-pilot/results/dispatch/README.md).** Space Western went **801 → 753 → 790** words after repair. Cassette Futurism stayed at 923. With the same colors, a crossing separates whole stops, while fixed legends frame removable job data. Both baselines solved the choice. A second agent recognized both directions from shuffled excerpts and preferred the candidates’ spatial and equipment distinctions, but found cargo verification clearer in the baselines. The follow-up restored the parody caution and kept the receipt. Focus stayed implicit. Recheck if the stops lose stock or distance on phones. Reverse `596fdbc` then `f0ad0ee`.
- **[Palette prompt](../tests/workflow-pilot/results/palette/brief.txt) · [#324 evidence](../tests/workflow-pilot/results/palette/README.md).** Cottagecore went **1,050 → 1,117**. Both baselines rejected hot pink. Both candidates kept bright or muted covers when the technique remained teachable. Keep text and focus on readable surfaces. The manual fallback needed both print descriptions. Reopen if another community contradicts the transfer or brightness hides the choice. Remove the Cottagecore check from `b5d84fd` while retaining the helper, then reverse `2fe2eee`.
- **[Motion prompt](../tests/workflow-pilot/results/response/brief.txt) · [#325 evidence](../tests/workflow-pilot/results/response/README.md) · [follow-up](../tests/workflow-pilot/results/response/follow-up/README.md).** Companion-Bot went **609 → 707 → 733**. A wag alone cannot confirm a save. Baselines already cancelled gestures. The [independent review of #335](https://github.com/alexiseverage/aesthetic-frontend-skills/pull/335#issuecomment-8197629148) flagged less explicit pressed states in the initial candidates. The first clarification left the inactive button ambiguous once. Both final replies preserved selection by specifying true for the active button and false for the other, with immediate text. The [separate Outrun control](../tests/workflow-pilot/results/response/follow-up/variant.txt) preserved the named emphasis. Restoration and return paths remained less explicit. Reopen for delayed replies or missed selection. Reverse `ec2037d` then `7f10f25`.
- **[Art direction prompt](../tests/workflow-pilot/results/specimen/brief.txt) · [#326 evidence and credits](../tests/workflow-pilot/results/specimen/README.md).** Wunderkammer went **1,385 → 1,389 → 1,469** after #322, including four metadata words from discovery before the 80-word commission. Both candidates ended hatching at the metal and tested the grip at drawer size. Baselines already distinguished the objects and requested enlarged detail that the candidates omitted. Keep the large inspection recess. Reopen if the grip or identification fails at size. Reverse only `c846b13`.
- **[Collection prompt](catalog-pilot/discovery-327/collection.txt) · [software prompt](catalog-pilot/discovery-327/software.txt) · [#327 evidence](catalog-pilot/discovery-327/README.md).** All three proposed mappings were accepted. “Organize a collection” added `1970s-recipe-card-libraries` (**1,804 → 1,808**) and Wunderkammer. “Software interface” added `napster-era-p2p-clients` (**1,132 → 1,135**). Only metadata grew. Three previously unmatched cases found cards, specimens or a peer queue. Early Internet and Logic Waveform Viewers stayed selected for their controls. Poster and menu stayed unmatched. These prompts specify the row. Test unaided discovery before generalizing. Reverse `4653398` with its tests and generated listings, preserving later guidance.

## Release checks and recovery

At `e0c6d65`, the public release passed hosted CI and local `make check`, including generated artifacts and 295 tests. Explicit strict `--require-authoring-format` checks passed for all 63 changed profiles. Full-depth discovery found Literacy, Application and Audit. The individual records above include reader checks and applicable media reconciliation. An audit verifies the recorded grouping and counts. It cannot settle missing attribution, viewer response or rights.

The consumer synchronized the [published guidance revision](https://github.com/alexiseverage/aesthetic-frontend-skills/commit/666534ce6d017cbecb19d123ae64857ef47d90df). Upstream verification, 709 unit tests, 17 synchronization tests, TypeScript, Biome with warnings, production build, 22 local smoke checks and 42 local production checks passed. After deployment on 2026-12-29, live checks covered discovery, navigation, alias handling and focus across five examples including both updated entries at 390, 768 and 1,440 px. Hosted Carnival timeouts at 320 and 768 px passed on retry at the same commit. Nine further local repeats passed. The cause remains open. Capture the failing state and timing if it recurs.

The [eligible installation comparison](current-synthesis-301.md#checks) matched the published pin after every later release through `e0c6d65` across 498 entries, three redirects, ordered manifest records and 537 index rows. No further pin change was needed. To roll back an installed decision, retain independent research, repeat those checks and synchronize the verified replacement. For a downstream rollback restore the prior pin, lock, installed files, snapshot and digest together, then verify upstream and repeat deployment checks. Withdrawing this report alone changes no installed input.
