<p align="center">
  <a href="https://aesthetic-design.art"><img src="screenshots/aesthetic-frontend-skills-logo.webp" alt="Aesthetic Frontend Skills" width="420" /></a>
</p>

<p align="center">
  <a href="https://aesthetic-design.art"><img alt="Browse the website" src="https://aesthetic-design.art/badges.svg?badge=browse" height="32" /></a>
  <a href="https://skills.sh/alexiseverage/aesthetic-frontend-skills"><img alt="Install on skills.sh" src="https://aesthetic-design.art/badges.svg?badge=skills" height="32" /></a>
  <a href="https://aesthetic-design.art/showcase"><img alt="Aesthetics catalog" src="https://aesthetic-design.art/badges.svg?badge=aesthetics" height="32" /></a>
  <a href="LICENSE"><img alt="MIT license" src="https://aesthetic-design.art/badges.svg?badge=license" height="32" /></a>
</p>

Three skills help your coding agent turn named aesthetics into frontend design direction. Use them to choose a look, apply it to a working interface, or review how faithfully a page expresses it.

## Quick install

```sh
npx skills add alexiseverage/aesthetic-frontend-skills
```

Run this from your project and select all three skills for your agent. Apply and Audit both use the catalog that comes with Literacy. Add `-g` to install across projects.

[Example prompts](#example-prompts) · [Browse the catalog](skills/aesthetic-literacy/references/aesthetic-index.md) · [View on skills.sh](https://skills.sh/alexiseverage/aesthetic-frontend-skills)

## Aesthetic examples

<table>
  <tr>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=prescription-label-clarity"><img src="screenshots/readme/prescription-label-clarity.webp" alt="A white Paperleaf training label on amber shows the recipient, instructions and yellow warning beside dose and refill controls." width="480" height="210" /><br /><strong>Prescription Label Clarity</strong></a></td>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=polish-poster-school"><img src="screenshots/readme/polish-poster-school.webp" alt="An eye-shaped flower on an ochre theatre poster with irregular black lettering" width="480" height="210" /><br /><strong>Polish Poster School</strong></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=harm-reduction-zine"><img src="screenshots/readme/harm-reduction-zine.webp" alt="A black and yellow Pack a Care Kit headline sits beside a tilted four-item pocket checklist." width="480" height="210" /><br /><strong>Harm Reduction Zine</strong></a></td>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=claymorphism"><img src="screenshots/readme/claymorphism.webp" alt="The Pebble habit board pairs rounded lettering with a stack of apricot, mint and lilac clay pebbles" width="480" height="210" /><br /><strong>Claymorphism</strong></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=risograph"><img src="screenshots/readme/risograph.webp" alt="Ink and registration controls sit beside a cream proof where overlapping pink and blue shapes print dark navy." width="480" height="210" /><br /><strong>Risograph</strong></a></td>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=y2k"><img src="screenshots/readme/y2k.webp" alt="A silver System Alert 2000 dialog shows a rainbow title bar, a rollover test at 0% and glossy controls." width="480" height="210" /><br /><strong>Y2K</strong></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=decora-kei"><img src="screenshots/readme/decora-kei.webp" alt="A star and cherries hang from a pink sparkle kit card surrounded by translucent charms and beads." width="480" height="210" /><br /><strong>Decora Kei</strong></a></td>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=web-2-gloss"><img src="screenshots/readme/web-2-gloss.webp" alt="The PocketFiles organizer has glossy blue tabs, a green beta sticker and a gold seal" width="480" height="210" /><br /><strong>Web 2.0 Gloss</strong></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://aesthetic-design.art/showcase?aesthetic=op-art"><img src="screenshots/readme/op-art.webp" alt="Black and ivory stripes bend into an optical wave beneath the headline Look. Then look again." width="480" height="210" /><br /><strong>Op Art</strong></a></td>
    <td width="50%" align="center"><a href="https://aesthetic-design.art/showcase">Browse the full live showcase →</a></td>
  </tr>
</table>

## Which skill should I use?

| I want to… | Skill | What I get |
| --- | --- | --- |
| Choose a look or compare two directions | [Choose · `aesthetic-literacy`](skills/aesthetic-literacy/SKILL.md) | A named aesthetic and the cues that distinguish it, from type and materials to motion. |
| Restyle a page or brief a developer | [Apply · `aesthetic-application`](skills/aesthetic-application/SKILL.md) | Edits to the requested components, or a handoff with design tokens, component notes and implementation guidance. |
| Check an existing design against its intended aesthetic | [Audit · `aesthetic-audit`](skills/aesthetic-audit/SKILL.md) | A review of what works and a prioritized list of numbered findings tied to the page, screenshot or source you supplied. |

If you already know the aesthetic, start with Apply or Audit.

## Example prompts

Here’s how one brief can carry through a conversation with your agent.

**Choose a direction**

> I want my listening-room settings to feel like a pocket MiniDisc player. I remember the clear blue plastic and silver case. Which aesthetic fits a form I’ll use every day?

**Apply it to the project**

> Use Transparent / Translucent Electronics. Give the settings panel a clear blue rim and the Save button a molded edge. Keep the labels readable and check that my preferences still save after a reload.

**Review the result**

> Audit the panel and Save button against that direction using this screenshot and the current source. What reads as molded plastic? Where does the effect break down? Number the findings so I can pick a fix.

In the recorded pilot, a brown dashed edge made the Save button look flat. The reviewer flagged it as finding 2. Asking “Fix only finding 2” restored the blue molded lip. A repeat audit marked 2 resolved and kept the separate panel issue open under its original number. [Read the prompts and results](tests/workflow-pilot/selective-fix.md)

**For a developer handoff**, specify the format in your prompt.

> Give me a Y2K spec for this page in chat. Include CSS custom properties, font stacks for the wordmark and form labels, and any contrast issues the developer should check.

Apply also supports DTCG JSON for design tools. [See the worked Y2K token export](skills/aesthetic-application/EXAMPLES.md#ideal-response-pattern--full-spec-y2k)

## Data model

Explore **500 canonical aesthetics across 8 families**, with 3 compatibility redirects. Browse by family, alias or named variant. For example, *Outrun* takes you to *Synthwave* with an emphasis on racing and road grids. The index also groups reviewed entries by source form and interface task. [Explore the index](skills/aesthetic-literacy/references/aesthetic-index.md)

Each catalog entry describes palette, type, texture, shape, motion, spatial conventions and cultural markers. It identifies the defining cues and explains how to translate them into an interface. The installed skills use these entries directly. [Entry schema](skills/aesthetic-literacy/references/artifact-schema.md) · [Research profiles and source notes](knowledge/aesthetics/)

For integrations, `aesthetic-manifest.json` is the public machine-readable integration contract. It includes a schema version, counts, canonical identities, aliases and redirect targets. Reviewed entries can also include `sourceForms`, `interfaceTasks`, and `variants`. Each named variant has a `name` and an `emphasis` describing what it brings to the parent aesthetic. [JSON manifest](skills/aesthetic-literacy/references/aesthetic-manifest.json)

## Maintainer workflow

1. Follow the [authoring format and contributor checks](docs/authoring-format.md) for new entries and substantive revisions. Use the [canonical entry template](docs/templates/canonical-aesthetic-entry.md) with the [work and claim record template](docs/templates/work-and-claim-record.md).
2. After changing catalog entries, run `python3 scripts/generate_aesthetic_index.py` to refresh the family summary, Markdown index and JSON manifest.
3. When changing a skill’s routing, update its [trigger fixtures](tests/trigger-evals/). The [workflow pilot](tests/workflow-pilot/README.md) includes examples of project edits, handoffs and repeat audits.
4. Use the [research inventory](docs/research-inventory.md) to find open research tickets and record reviewed dispositions.

### Validation commands

From the repository root, use **Python 3.10 or newer** in a virtual environment, plus Node.js and npm for skill discovery.

```sh
python3 -m pip install -r requirements.txt
make check
npx skills add . -l --full-depth
```

`make check` validates the catalog, checks generated files and runs the test suite. The final command lists the three public skills.

Run `python3 scripts/compare_catalog.py` for the historical comparison or add `--latest` to check the current stable release online. Pull requests and pushes to `main` check both. See the [saved request checks](tests/routing-fixtures.md#release-comparison-342) for offline replay and migration review.

[MIT license](LICENSE)
