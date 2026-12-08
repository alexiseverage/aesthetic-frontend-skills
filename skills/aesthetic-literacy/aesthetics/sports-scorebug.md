---
slug: sports-scorebug
label: Sports Scorebug
family: technical-institutional
era: 1990s–present
aliases:
- score bug
- broadcast score overlay
- sports broadcast graphics
status: canonical
evidence_level: standard
related:
- high-performance-hmi
- j-gov-futurism
subsets: []
---

# Sports Scorebug

Sports Scorebug is the broadcast convention of giving score and game phase a stable place at the edge of play. A viewer entering mid-game can pair each team with its current score and understand the phase at a glance.

## Scope

Use it for a match stream, watch party, replay inspector, or live event board where viewers divide their attention between play and state. Take cues from the sport’s rules. Inning and outs give baseball its phase, while game and play clocks are separate values in American football.

## 7-Dimension Profile

**Palette**: Put scores and time on readable fields. Color and marks can reinforce a team name. Sportsnet uses colored cells, Apple’s baseball package uses crests in one dark panel, and FOX has used largely unbacked numerals.

**Type**: Give team names or short codes a fixed relationship to bold score numerals. Use comfortably readable clock and phase text and tabular digits in the app.

**Texture**: Flat, translucent, and textured enclosures all occur. Give each core value a clear ground over bright or dark footage.

**Shape**: Group teams and scores as repeatable cells. Reserve tabs or diagrams for rules that need them, such as down-and-distance or base occupancy.

**Motion**: Change routine values in place. Some broadcasts temporarily replace the bug with a goal message. In an interactive view, settle the score immediately and keep any emphasis outside the digits.

**Spatial**: Anchor the score module to an edge and hold its internal order as play moves or the camera cuts. A compact corner stack, side-by-side panel, and bottom strip can all preserve that relationship.

**Cultural markers**: Use the actual phase labels and game vocabulary. Distinguish live possession, the play clock, period remaining, base occupancy and numerical advantage.

## Non-Negotiables

**Non-negotiables**:

- Pair each team name with its score in stable, legible positions.
- Anchor the core to play, with the phase and applicable time close to the scores.
- Let clock, score and sport-specific state change independently.

## Connotation

**Mode:** Contemporary spectator broadcast. The edge anchor and glanceable state evoke a viewer tuning in to a game already under way.

## Related / Subsets

On a replay review, `high-performance-hmi` would organize an operator’s actions, alerts and feed health. A scorebug gives the spectator the current match situation beside the play. `j-gov-futurism` shares compact panels but uses them for a different institutional context.

## Frontend / UI Guidance

Compare Sportsnet’s side-by-side team fields with ESPN’s stacked pair in the [2024 Stanley Cup Final recap](https://www.nhl.com/news/topic/playoffs/2024/2024-series-o-news/top-10-moments-from-2024-stanley-cup-final) at 00:23 and 00:31 respectively. Both keep the name next to its score. In NBC’s [Texans–Steelers recap](https://www.nbcsports.com/watch/nfl/nfl-highlights-pittsburgh-steelers-13-houston-texans-10) at 00:24 and 00:26, the down-and-distance tab changes which team it sits under, with the score remaining 10–10 across the edit. Treat possession as a separate field.

For a futsal replay, give the viewer three keyboard-operable moments. Start from a 2–1 lead, then switch possession without changing that lead, then show the 2–2 equalizer. Keep the team order and score cells in place. A viewer at 320 px should be able to name the leading team or the tie, the time remaining, and the team with possession after each selection. A score that vanishes during the equalizer or a team that changes sides on a turnover fails the task.

## CSS Translation

Group fixed score slots with flexible team labels in a grid. Let long labels wrap beside or above their numerals at narrow widths, and keep the phase, time and possession readable as the rest of the layout reflows. Give play controls an ordinary focus treatment. Publish selected values in text immediately, combine each selected moment into one polite announcement, and suppress optional animation in reduced motion.

## Typography / Fonts

Use a legible UI sans with coverage for actual team names. Set the score and clock in tabular figures. Read team names as text even when codes, crests or colors are present.

## Cultural / Ethical Notes

Use an original graphic system for a new product. Link to broadcast analysis without reproducing broadcaster or team assets unless the relevant rights are cleared.

## Anti-Patterns

- A decorative sports masthead with no current game state.
- A score roll that briefly presents an incorrect or hidden score during a user-selected update.
- A color-only possession cue or a ticker that displaces the primary score.
