---
slug: sports-scorebug
label: Sports Scorebug
first_researched: "2026-06-16"
last_updated: "2026-12-08"
source: mixed
image_count: 16
evidence_level: standard
new_aesthetic: false
aliases: ["score bug", "broadcast score overlay", "sports broadcast graphics"]
authoring_format: 1
---

# Sports Scorebug

## Current Synthesis — 2026-12-08

A sports scorebug is an edge-anchored broadcast graphic for a viewer joining play in progress. Team identifiers stay paired with their scores. Nearby fields supply time and the sport’s current phase, such as a quarter, period, or inning and outs. A viewer can find the new value in a familiar place even as play and camera framing change. The [same 2024 Stanley Cup game](#sportsnet-feed-oilers-at-panthers-stanley-cup-final-game-7) made that relationship legible in both Sportsnet’s side-by-side team cells and ESPN’s stacked team rows on ABC. [Bally’s May 2024 baseball broadcast](#red-sox-at-twins-pitch-clock-violation) spreads the bug and ticker along the bottom edge. In the inspected baseball strips, inning and outs communicate the game phase and the pitch timer is a separate transient value.

Persistence describes the job of the graphic during play. Some packages temporarily replace the core with a goal message or drop it during a replay. The observations come from edited 2023–2026 highlights and one 2021 production guide, with the strongest coverage in North American hockey, baseball and American football. A Premier League match adds one English soccer example. This sample supports a practical layout and state relationship. It leaves exact event-to-graphic latency, first use, naming history, and global package prevalence open.

## Dimension Synthesis

| Dimension | Supported relationship | Variations and design implications |
|---|---|---|
| Palette | Foreground/background contrast keeps information readable across varying video. Team cues remain adjacent to their scores. | Sportsnet uses colored team cells, Apple TV+ uses crests on one enclosing dark surface, and FOX’s 2026 NFL example sets large white numerals largely directly against the image. A solid app surface is a proposed readability default. |
| Type | Short team identifiers, compact phase labels, and prominent score numerals support repeated scanning. | Several use only crests to identify the teams in small cells. Propose tabular digits and full accessible names for the web. The clips do not establish actual font metrics or settings. |
| Texture | Material treatment is secondary to locating the team, score and phase. | FOX’s 2024 baseball bug has textured fields, NESN’s 2021 baseball specimen shows a beveled enclosure, and Apple’s translucent panel is flatter. |
| Shape | A score tends to be paired visibly with its team and has a predictable place after an update. | A baseball diamond denotes occupied bases; a moving American-football down-and-distance tab assigns the current drive to a team. Sport-specific shapes encode different states. |
| Motion | Routine clock ticks replace values in place. Event moments can introduce a separate band or temporarily replace the scorebug. | There is no common measured easing or duration in the sample. A display that should always expose the current value can put optional emphasis outside the numbers. |
| Spatial | A reference area stays at an edge of the video while the field of play pans or cuts. Core and extended state have different space requirements. | Upper-left, lower-right, lower-center and bottom strip all occur. In reflow, reserve score and phase fields before ancillary labels. |
| Cultural markers | Period, inning arrow, downs, play timer, power-play timer, base occupancy and elapsed time have specific rules. | A hockey power play denotes numerical advantage. The glow or position of a base marker denotes occupancy. Neither alone reports who currently holds a ball or puck. |

## Image Descriptions

The [media ledger](sports-scorebug/media-ledger.json) records 17 inspected views of 16 underlying works. The qualifying works are 11 broadcast feeds or game telecasts and five separately named static insert designs from one Daktronics/NESN manual. The two NBC edits of Texans–Steelers are one work. The 2024 NHL recap contains two separately credited graphics feeds of one game, each with its own mark, arrangement, and sampled range. The 2025 Sportsnet games are separate telecasts in the same package. The basketball specimen keeps its compact and expanded views together. Each sample below is link-only.

## Work and Claim Record (v1)

### Yankees at Dodgers, World Series Game 1

- **Work ID:** `fox-world-series-2024-g1`. FOX Sports broadcast. 2024-10-25. Dodger Stadium, Los Angeles, United States. Digital broadcast overlay. 2024 World Series.
- **Inspected view:** `fox-world-series-2024-g1-clip` · Playable. 1280 × 720. Lower right. FOX World Series mark is separately at upper right. Accessed 2026-12-08. [Original source](https://www.mlb.com/video/freddie-freeman-hits-a-grand-slam-1-to-right-field-chris-taylor-scores-to) · [Inspected media](https://mlb-cuts-diamond.mlb.com/FORGE/2024/2024-10/25/1f63eb4b-5d716856-889ba75a-csvm-diamondgcp-asset_1280x720_59_4000K.mp4)
- **Observation:** At 00:05 both team panels bracket the inning and outs, with three yellow base diamonds. At 00:14 the score is still 3–2. At 00:15 the right score shows 6, the center shows Final/10, and the diamonds have gone neutral. At 00:16 the right team label is back under the grand-slam topper. A hitter callout replaces the bug in the samples at 00:20 and 00:22. The final core is back at 00:24.
- **Handling:** MLB highlight edit. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Red Sox at Twins, pitch-clock violation

- **Work ID:** `bally-twins-2024-05-03`. Bally Sports North broadcast. 2024-05-03. Target Field, Minneapolis, United States. Digital broadcast overlay. 2024 MLB regular season.
- **Inspected view:** `bally-twins-2024-05-03-clip` · Playable. 1280 × 720. Persistent bottom bar. Left group holds the game state and the right strip carries unrelated sports promotions and scores. Accessed 2026-12-08. [Original source](https://www.mlb.com/video/twins-score-a-run-on-a-pitch-clock-violation) · [Inspected media](https://mlb-cuts-diamond.mlb.com/FORGE/2024/2024-05/03/7980b360-c2ea72db-1c49c7a8-csvm-diamondx64-asset_1280x720_59_4000K.mp4)
- **Observation:** At 00:00 the small central pitch timer reads 2 inside the occupied-base diagram. That timer is gone at 00:02, with score still 0–2 and count 3–1. At 00:05–00:08 a splitter and pitch-speed tag briefly takes the inning cell. The base diamonds and score columns stay put. In the inspected score-bearing interval the bug shows 0–2. MLB describes a subsequent run, which this excerpt does not show in the bug.
- **Handling:** MLB highlight edit. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Brewers at Orioles, Sánchez two-run homer

- **Work ID:** `apple-brewers-2024-04-12`. Apple TV+ Friday Night Baseball broadcast. 2024-04-12. Oriole Park at Camden Yards, Baltimore, United States. Digital broadcast overlay. 2024 Friday Night Baseball.
- **Inspected view:** `apple-brewers-2024-04-12-clip` · Playable. 1280 × 720. Upper-left two-line bug. Secondary predictive statistic is at the opposite bottom edge. Accessed 2026-12-08. [Original source](https://www.mlb.com/brewers/video/gary-sanchez-s-two-run-homer-1) · [Inspected media](https://mlb-cuts-diamond.mlb.com/FORGE/2024/2024-04/12/d2b2f6f1-cb81457d-4aa289c1-csvm-diamondx64-asset_1280x720_59_4000K.mp4)
- **Observation:** At 00:00–00:02 the same lower-right cell reads :06, :05 and :04. It reads 92 MPH at 00:05 and P:28 at 00:07. The score separately changes from 0–0 at 00:11 to 2–0 at 00:12, with the base diagram cleared and the count reset. The top-of-second label, team order and module position hold across those states. A replay removes the bug at 00:21 and the 2–0 bug returns by 00:23.
- **Handling:** MLB/Brewers highlight edit. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Pirates at Red Sox, Yoshida two-run homer

- **Work ID:** `boston-home-2023-04-03`. Boston home telecast attributed to NESN. 2023-04-03. Fenway Park, Boston, United States. Digital broadcast overlay. 2023 MLB regular season.
- **Inspected view:** `boston-home-2023-04-03-clip` · Playable. 1280 × 720. Upper-left grid. MLB also labels this source feed as home. Accessed 2026-12-08. [Original source](https://www.mlb.com/video/masataka-yoshida-homers-1-on-a-fly-ball-to-left-center-field-justin-turne) · [Inspected media](https://mlb-cuts-diamond.mlb.com/FORGE/2023/2023-04/03/a5351a4e-e765fa77-5d6df00d-csvm-diamondx64-asset_1280x720_59_4000K.mp4)
- **Observation:** The lower right reads :06 in a red cell at 00:00, P:9 at 00:01, and 96 MPH at 00:03. At 00:08.50 BOS reads 1. A bright horizontal wipe blurs the BOS score and count at 00:09. At 00:09.50 the stable cells read PIT 3, BOS 3, count 0–0, and empty bases. An attached home-run notice appears below.
- **Handling:** MLB highlight edit. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Sportsnet feed, Oilers at Panthers, Stanley Cup Final Game 7

- **Work ID:** `sportsnet-cup-2024-g7`. Sportsnet Canadian broadcast. 2024-06-24. Amerant Bank Arena, Sunrise, United States. Digital broadcast overlay. 2024 Stanley Cup Final on Sportsnet.
- **Inspected view:** `sportsnet-cup-2024-g7-clip` · Playable. 1280 × 720. Recap video titled SCF, Gm7: EDM @ FLA Recap. Read the upper left. Accessed 2026-12-08. [Original source](https://www.nhl.com/news/topic/playoffs/2024/2024-series-o-news/top-10-moments-from-2024-stanley-cup-final) · [Inspected media](https://players.brightcove.net/6415718365001/default_default/index.html?videoId=6355637309112)
- **Observation:** EDM and FLA stay side by side beside a right-hand period and clock at 17:43 at 00:23 and 17:39 at 00:28. Shots are on a separate row. At 00:29 the score components have cleared and the Sportsnet mark remains. The edit then presents a different broadcaster overlay.
- **Handling:** NHL recap edit using Sportsnet and ESPN game feeds. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### ESPN on ABC feed, Oilers at Panthers, Stanley Cup Final Game 7

- **Work ID:** `espn-cup-2024-g7`. ESPN graphics on the ABC telecast. 2024-06-24. Amerant Bank Arena, Sunrise, United States. Digital broadcast overlay. 2024 Stanley Cup Final on ABC.
- **Inspected view:** `espn-cup-2024-g7-clip` · Playable. 1280 × 720. Same edited recap as the Sportsnet view. Read the alternate feed at upper left. Accessed 2026-12-08. [Original source](https://www.nhl.com/news/topic/playoffs/2024/2024-series-o-news/top-10-moments-from-2024-stanley-cup-final) · [Inspected media](https://players.brightcove.net/6415718365001/default_default/index.html?videoId=6355637309112)
- **Observation:** The period and clock sit left of vertically stacked team rows at 00:31–00:32. At 00:34–00:35 the power-play countdown goes 0:02 to 0:01 while the game clock goes 15:41 to 15:40. The same lower band reads FULL STRENGTH at 00:36–00:38 and is absent at 00:40. At 00:43 the 0–0 score shows time 15:33. A Florida goal graphic replaces the core at 00:44–00:47. The restored score is still 0–0 at 00:48 and shows Florida 1 at 00:49, with clock 15:33 at both checkpoints.
- **Handling:** NHL recap edit using Sportsnet and ESPN game feeds. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Panthers at Oilers, Stanley Cup Final Game 2

- **Work ID:** `sportsnet-cup-2025-g2`. Sportsnet Canadian broadcast. 2025-06-06. Rogers Place, Edmonton, Canada. Digital broadcast overlay. 2025 Stanley Cup Final on Sportsnet.
- **Inspected view:** `sportsnet-cup-2025-g2-clip` · Playable. 1280 × 720. HIGHLIGHTS | Draisaitl Goal 06.06.25. Read the upper-left score and power-play strip. Accessed 2026-12-08. [Original source](https://www.nhl.com/oilers/news/game-recap-panthers-5-oilers-4-2ot-game-2-06-06-25) · [Inspected media](https://players.brightcove.net/6415718365001/default_default/index.html?videoId=6373971215112)
- **Observation:** At 00:01 both teams show 2, the first-period clock reads 7:37 and the separate Edmonton power-play timer reads 1:50. At 00:15 those clocks read 7:23 and 1:36. At 00:16 the fixed Sportsnet mark stays while an Oilers graphic replaces the team and clock cells. An orange POWER PLAY GOAL panel is present at 00:17–00:19. At 00:20 the score is back as FLA 2, EDM 3 at the stopped 7:23. The power-play strip has cleared.
- **Handling:** Edmonton Oilers highlight edit on NHL.com. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Oilers at Panthers, Stanley Cup Final Game 4

- **Work ID:** `sportsnet-cup-2025-g4`. Sportsnet Canadian broadcast. 2025-06-12. Amerant Bank Arena, Sunrise, United States. Digital broadcast overlay. 2025 Stanley Cup Final on Sportsnet.
- **Inspected view:** `sportsnet-cup-2025-g4-clip` · Playable. 1280 × 720. HIGHLIGHTS | Walman Goal 06.12.25. Read score, shots and clock at upper left. Accessed 2026-12-08. [Original source](https://www.nhl.com/oilers/news/game-recap-oilers-5-panthers-4-ot-game-4-06-12-25) · [Inspected media](https://players.brightcove.net/6415718365001/default_default/index.html?videoId=6374214128112)
- **Observation:** EDM shots go from 27 at 00:02 to 28 at 00:06 while the 3–3 score holds and the clock counts down. At 00:12 the score is 3–3 at 6:24. At 00:13 a blue transition covers the core. The Oilers wordmark at 00:14 gives way to an orange GOAL panel at 00:15–00:16. At 00:17 only the Sportsnet mark remains.
- **Handling:** Edmonton Oilers highlight edit on NHL.com. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Texans at Steelers, Sunday Night Football

- **Work ID:** `nbc-texans-steelers-2026`. NBC Sports Sunday Night Football broadcast. 2026-12-06. Acrisure Stadium, Pittsburgh, United States. Digital broadcast overlay. 2026 NFL Week 13 on NBC/Peacock.
- **Inspected view:** `nbc-texans-steelers-2026-clip` · Playable. 1920 × 1080. Centered lower-edge scorebug. Compare the tabs directly beneath each team and the clock in the central disc. Accessed 2026-12-08. [Original source](https://www.nbcsports.com/watch/nfl/nfl-highlights-pittsburgh-steelers-13-houston-texans-10)
- **Observation:** At 00:11 the down-and-distance tab is below Pittsburgh. At 00:12 it is below Houston after an edit to the next quarter. In the fourth quarter it sits below Houston at 00:24–00:25 and under Pittsburgh at 00:26, with 10–10 throughout that second comparison. The change is across edited plays. At 00:40 the game clock reads 0:03 and at 00:43 it reads 0:00. With the clock still at 0:00 the Pittsburgh digits show 10 at 00:46, a transient 12 at 00:47, then 13 at 00:48. Houston, Pittsburgh and the clock keep their positions.
- **Handling:** NBC Sports highlight edit. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

- **Inspected view:** `nbc-texans-steelers-2026-interception` · Playable. 1920 × 1080. Same game and graphics feed as the recap. The tab under Pittsburgh is readable at the bottom edge. Accessed 2026-12-08. [Original source](https://www.nbcsports.com/watch/nfl/kamari-lassiter-intercepts-mason-rudolph-late-in-texans-vs-steelers)
- **Observation:** At 00:00–00:02 the play clock goes from 03 to 01 while the game clock holds 4:51. At 00:04 the play clock has reset to 40 and game clock has started moving. The Pittsburgh down-and-distance tab is still present at 00:14. It is gone at 00:16 after the interception, with score still 10–10 and the game clock stopped at 4:38. The clip does not reach Houston’s next offensive snap. Field-tracked graphics and yard markers move with the camera while the HUD stays fixed.

### Dolphins at Broncos, Harvey touchdown

- **Work ID:** `fox-dolphins-broncos-2026`. FOX Sports NFL broadcast. 2026-12-06. Empower Field at Mile High, Denver, United States. Digital broadcast overlay. 2026 NFL Week 13 on FOX.
- **Inspected view:** `fox-dolphins-broncos-2026-clip` · Playable. 1920 × 1080. Watch the separated lower-center scores with the third-down tab above Denver. Source page identifies the play. Inspected file is the FOX edit. Accessed 2026-12-08. [Original source](https://www.denverbroncos.com/video/qb-bo-nix-delivers-touchdown-pass-to-rb-rj-harvey-broncos-vs-dolphins) · [Inspected media](https://statics.foxsports.com/mediacloud/fmc-8qopv120eab9oz2h/HARVEY_TD_lowres.mp4)
- **Observation:** Game clock ticks 5:42 to 5:39 between 00:00 and 00:03. The play-clock suffix goes from :01 through :00 then disappears from the right edge of the 3RD & 12 tab. The wide fixed numerals keep positions without a full backing plate. At 00:10–00:11 the clock holds 5:32 with Miami 3 and Denver 27 still visible. This edit ends before the score updates.
- **Handling:** FOX Sports short highlight. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Newcastle United v Sunderland, Premier League Matchweek 14

- **Work ID:** `pl-newcastle-sunderland-2026`. Premier League broadcast graphics as shown on NBC Sports. 2026-12-06. St. James’ Park, Newcastle upon Tyne, England. Digital broadcast overlay. 2026–27 Premier League Matchweek 14.
- **Inspected view:** `pl-newcastle-sunderland-2026-clip` · Playable. 1920 × 1080. Extended HLs: Newcastle v. Sunderland Matchweek 14. Read the upper-left score and elapsed clock. Accessed 2026-12-08. [Original source](https://www.nbcsports.com/soccer/live/newcastle-vs-sunderland-live-updates-score-goals-highlights-stats-2026-december-6) · [Inspected media](https://link.theplatform.com/s/BxmELC/media/wGOAO6ZQbXZg?formats=MPEG4)
- **Observation:** The elapsed clock grows from 0:05 at 00:42 to 0:10 at 00:47. The score remains 0–0 at 04:15 and is 0–1 by 04:28. At 05:29 Sunderland already leads 1–0. The bug is replaced by a player-and-goal band from 05:30 through the 05:34 sample and restores the 0–1 core by 05:36, with the clock now 51:14. This presentation does not encode which team currently has the ball.
- **Handling:** NBC Sports extended highlights from the NBCSN feed. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### NESN football scorebug

- **Work ID:** `nesn-2021-football`. Daktronics, graphics supplier for NESN. 2021. United States, NESN package. Production insert specimen. Support Document for NESN 2021 Graphics.
- **Inspected view:** `nesn-2021-football-specimen` · Still. 3467 × 1950. Page 4, upper horizontal scorebug. Accessed 2026-12-08. [Original source](https://www.daktronics.com/web-documents/guides/nesn%20insert%20graphic%20package.pdf#page=4)
- **Observation:** Adjacent colored team fields place paired labels and scores before neutral period, clock and down-and-distance cells. The sponsor sits in a separate strip above.
- **Handling:** Daktronics support PDF. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### NESN basketball scorebug

- **Work ID:** `nesn-2021-basketball`. Daktronics, graphics supplier for NESN. 2021. United States, NESN package. Production insert specimen. Support Document for NESN 2021 Graphics.
- **Inspected view:** `nesn-2021-basketball-specimen` · Still. 3467 × 1950. Page 5, two upper views of one scorebug. Accessed 2026-12-08. [Original source](https://www.daktronics.com/web-documents/guides/nesn%20insert%20graphic%20package.pdf#page=5)
- **Observation:** Basic and expanded states both stack team rows with larger aligned scores and a dark clock strip below. In the expanded example, timeouts append to the left and bonus states to the right of the team rows.
- **Handling:** Daktronics support PDF. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### NESN hockey scorebug

- **Work ID:** `nesn-2021-hockey`. Daktronics, graphics supplier for NESN. 2021. United States, NESN package. Production insert specimen. Support Document for NESN 2021 Graphics.
- **Inspected view:** `nesn-2021-hockey-specimen` · Still. 3467 × 1950. Page 6, upper-left scorebug. Accessed 2026-12-08. [Original source](https://www.daktronics.com/web-documents/guides/nesn%20insert%20graphic%20package.pdf#page=6)
- **Observation:** Two team cells are level with each other. Period and single clock sit above those cells. The example does not show a separate timeout or possession field.
- **Handling:** Daktronics support PDF. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### NESN lacrosse scorebug

- **Work ID:** `nesn-2021-lacrosse`. Daktronics, graphics supplier for NESN. 2021. United States, NESN package. Production insert specimen. Support Document for NESN 2021 Graphics.
- **Inspected view:** `nesn-2021-lacrosse-specimen` · Still. 3467 × 1950. Page 6, upper-right scorebug. Accessed 2026-12-08. [Original source](https://www.daktronics.com/web-documents/guides/nesn%20insert%20graphic%20package.pdf#page=6)
- **Observation:** This separately titled variant keeps the same sample team scores as the hockey specimen and inserts a different center numeric cell in the upper strip. Its role is not labeled in the still.
- **Handling:** Daktronics support PDF. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### NESN baseball scorebug

- **Work ID:** `nesn-2021-baseball`. Daktronics, graphics supplier for NESN. 2021. United States, NESN package. Production insert specimen. Support Document for NESN 2021 Graphics.
- **Inspected view:** `nesn-2021-baseball-specimen` · Still. 3467 × 1950. Page 7, upper-left scorebug. Accessed 2026-12-08. [Original source](https://www.daktronics.com/web-documents/guides/nesn%20insert%20graphic%20package.pdf#page=7)
- **Observation:** Two stacked team scores pair with an outs/count column and an inning/base diagram column. Occupied bases are yellow. Pitch count and pitch speed are in their own row.
- **Handling:** Daktronics support PDF. Link and analyze only. Reuse permission and specific rights holder unconfirmed 2026-12-08 from the source page. No display, crop, download offering or production reuse cleared.

### Reporting and naming context

- **Work ID:** `scorebug-origin-reporting`. Larry Stewart, contemporary television coverage of Fox’s all-the-time graphic in the Los Angeles Times, 1994. Sports Business Journal, retrospective account with David Hill, 2025. United States reporting on United States and UK television production.
- **Inspected view:** `foxbox-1994-report` · Source text. Opening discussion of the always-present game score and Hill’s graphics direction. Accessed 2026-12-08. [Los Angeles Times](https://www.latimes.com/archives/la-xpm-1994-09-30-sp-44774-story.html)
- **Inspected view:** `hill-2025-retrospective` · Source text. Passage naming the Sky box, Fox box and Hill’s preferred wording. Accessed 2026-12-08. [Sports Business Journal](https://www.sportsbusinessjournal.com/sb-blogs/sbj-unpacks/2025/05/05/)
- **Handling:** Cite and paraphrase. These accounts establish context and add zero visual works. No archived original from the 1990s was directly inspected.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `scorebug-practice-context` · Documented | The 1994 Los Angeles Times report `foxbox-1994-report` describes Fox’s all-the-time score as an unusual change to American football broadcasting at the time. The practitioner retrospective `hill-2025-retrospective` links the design to the Sky box on Premier League coverage. | High for the attributed accounts and the 1994 appearance. The corpus leaves earlier precedents, terminology’s first use and precise chronology unresolved. The catalog name denotes a broadcast convention. |
| `team-score-neighborhood` · Observed | The `sportsnet-cup-2024-g7-clip` places both team scores side by side and time to their right. At `espn-cup-2024-g7-clip` the two score rows stack and time is on their left. The `bally-twins-2024-05-03-clip` is a bottom rail with a separate ticker. | High for named extracts. A fixed corner, team-color background, crest or specific brand motif need not survive a change of package. |
| `score-separate-from-clock` · Measured · Timed | In `nbc-texans-steelers-2026-clip`, 00:40–00:43 advances the game clock from 0:03 to 0:00 at a 10–10 score. Pittsburgh is still 10 at 00:46 and reaches 13 by 00:48 at the same 0:00. The sampled 12 at 00:47 is a transitional graphic state. In `apple-brewers-2024-04-12-clip`, 00:00–00:02 counts down the pitch timer with score fixed. Later, 00:11–00:12 updates the runs and bases in their own positions. | High for the sampled timecodes. Intermediate numerals and cut timing cannot resolve data-feed or officiating latency. |
| `possession-tab-changes-attachment` · Measured · Timed | In `nbc-texans-steelers-2026-clip`, Houston owns the down-and-distance tab at 00:24–00:25 and Pittsburgh owns it at 00:26. Both states have scores of 10–10. The later interception view `nbc-texans-steelers-2026-interception` still has the tab under Pittsburgh at 00:14 and has neither tab at 00:16. | High for state and placement at sampled frames. The montage cuts across drives. The second edit shows clearance before replay, with no resumed Houston snap. Neither determines the live switch duration. The English soccer view uses no comparable live possession tab. |
| `the-sport-controls-the-clock` · Observed · Timed | A game clock and a power-play timer occupy different fields in `sportsnet-cup-2025-g2-clip` at 00:01–00:15. In `espn-cup-2024-g7-clip` at 00:34–00:40 a lower band counts down, reports full strength, then clears while the first-period clock continues. The elapsed clock counts upward in `pl-newcastle-sunderland-2026-clip` at 00:42–00:47. | High for the visible time direction and state changes. The identical media name for the hockey recaps does not imply identical feed graphics. |
| `event-banner-exception` · Observed · Timed | At 00:16–00:19 in `sportsnet-cup-2025-g2-clip` the Oilers panel replaces the core and the score returns by 00:20. In `sportsnet-cup-2025-g4-clip` only the network mark remains by 00:17. In `pl-newcastle-sunderland-2026-clip` the goal band replaces the already-updated score at 05:30–05:34 and the score is back at 05:36. | High for observed order and intervals. The Bally clip instead exchanges an inning display for pitch speed briefly, and the Apple clip settles its new score in place. There is no shared banner duration. |
| `sport-specific-geometry` · Observed | The baseball specimen `nesn-2021-baseball-specimen` organizes outs, count, inning and base occupancy alongside stacked scores. In `nesn-2021-basketball-specimen` the expanded panel keeps team rows identifiable while attaching timeouts and bonus. The hockey and lacrosse inserts in `nesn-2021-hockey-specimen` and `nesn-2021-lacrosse-specimen` share a lower team structure but use different upper subdivisions. | High for static material and reading order. Sample values in a production guide are examples. The lacrosse specimen’s extra number is unlabeled and its operation remains unknown. |
| `dockside-persistent-state` · Proposed | The [original Dockside Cup replay](../../tests/workflow-pilot/sports-scorebug/index.html) combines stable team-score positions with independently changing clock and possession text. The control sets the settled state immediately and announces one summary. | Local interface decision tested at narrow width, enlarged text and with motion suppressed. Template values, palette, spacing, and update behavior are design choices. |

## Analysis

The timed claims use decoded frames sampled at the listed media-relative offsets in the official MP4 renditions or broadcaster player sources, excluding ads and player chrome. Values were read from the score region of the full supplied video. The ledger records the full dimensions, locators, frame samples and checksums. The timestamps are position brackets in the published edits. They are not frame-accurate production timings. The official highlight montages cut across plays, and countdowns printed in the bug follow the sports rules rather than highlight playback position.

Eleven video works cover four sports and nine graphics presentations, with repeated Sportsnet views permitting cross-season and same-package comparison. Five production stills add college basketball and lacrosse design specimens, not broadcast playback for those sports. Counting the 16 qualifying works meets the ten-work floor and exceeds the three-playable-source minimum. The 30-work working target is open. Edited clips and one production supplier carry the sample, which favors English-language feeds. Fox’s Super Bowl links and an older NBC clip no longer exposed playable footage in the tested routes. The NBA Finals page was reachable as a lead but its clip did not resolve. No qualifying work was taken from those leads. The audit records 12 inspected source files for the qualifying views and their duplicate, zero thumbnail records, and zero research assets redistributed. The [ledger exclusions](sports-scorebug/media-ledger.json) record rejected leads and grouping decisions.

The added footage narrows earlier claims about short functional motion, always-on graphics, team-color rails, and a full game clock. Confidence is high for visible attachment, hierarchy and location in the sampled feeds. Exact typography metrics, motion curves, color specifications and unedited update latency remain unknown. Proposed web guidance preserves the score, clock and competition phase in content through a turnover, score change or optional emphasis, even when a broadcast might hide it for a celebration panel.

## Connections

On the same futsal review brief, [High-Performance HMI](high-performance-hmi.md) would foreground the operator’s exception triage, input health and interventions. The scorebug addresses a spectator who needs who leads, what time is left and who has possession while following play. [J-Gov Futurism](j-gov-futurism.md) shares a density of labels and narrow panels, with a different subject and reading sequence.

The [application trial](../../tests/workflow-pilot/sports-scorebug.md) records the controls, neighbor comparison and browser results. Send sourced corrections through the [public issue tracker](https://github.com/alexiseverage/aesthetic-frontend-skills/issues).

## Research Updates

- 2026-12-08: Directly inspected broadcaster clips and Daktronics production specimens, documented clock, score and possession intervals independently, and revised the installed entry through the replay trial. The original two generic links are contextual leads. The previous sizing and animation generalizations are superseded by package-specific observations. See the [reviewed disposition](sports-scorebug/research-disposition.json).
- 2026-06-16: Initial profile, 2 declared links and limited evidence. The [archived original profile](sports-scorebug/research-log.md) preserves the first synthesis, candidates, evidence level and rationale.
