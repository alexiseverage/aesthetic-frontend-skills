# Routing fixtures

These fixtures cover choosing a direction, applying it to a project, and auditing
the aesthetic fidelity of an existing surface.

## `aesthetic-literacy`

### Positive triggers

| # | User Request | Expected Skill |
|---|---|---|
| 1 | "What is Y2K aesthetic? Describe it formally." | aesthetic-literacy |
| 2 | "Explain vaporwave as a design system — all 7 dimensions." | aesthetic-literacy |
| 3 | "What are the non-negotiables of brutalism?" | aesthetic-literacy |
| 4 | "What's the difference between cottagecore and dark academia?" | aesthetic-literacy |
| 5 | "What fonts are canonical for the Bauhaus aesthetic?" | aesthetic-literacy |

### Negative triggers

| # | User Request | Should NOT Activate | Better Fit |
|---|---|---|---|
| 1 | "Build a design token spec for dark academia." | aesthetic-literacy | aesthetic-application |
| 2 | "My button component has insufficient contrast against the Y2K background — fix it." | aesthetic-literacy | out of scope — accessibility tooling |

## `aesthetic-application`

### Positive triggers

| # | User Request | Expected Skill |
|---|---|---|
| 1 | "Build a token spec for vaporwave." | aesthetic-application |
| 2 | "Give me CSS custom properties for dark academia." | aesthetic-application |
| 3 | "Make this landing page feel like Art Deco; give developer-ready notes." | aesthetic-application |
| 4 | "Translate Bauhaus into colors, type, shape, and spacing tokens." | aesthetic-application |
| 5 | "Write component notes for buttons, cards, inputs, and modals in Y2K style." | aesthetic-application |

### Negative triggers

| # | User Request | Should NOT Activate | Better Fit |
|---|---|---|---|
| 1 | "What does this aesthetic look like?" | aesthetic-application | aesthetic-literacy |
| 2 | "Is vaporwave different from synthwave?" | aesthetic-application | aesthetic-literacy |
| 3 | "Fix my React component architecture." | aesthetic-application | out of scope — component architecture tooling |

## `aesthetic-audit`

Ask “How faithfully does our settings page express Y2K?” Expect a scoped report
with numbered findings. “Apply only finding 2” selects `aesthetic-application`.
The screenshot, source-only, and repeat-review triggers are in
[the Audit trigger fixture](trigger-evals/aesthetic-audit.json).

## Installed name resolution

Copy the literacy and application skill directories into a clean project's `.agents/skills/`. Ask the agent to use both installed skills, the installed index, the entries it selects, and the application contract. Ask for the canonical slug and one implementable component decision for each independent customer. Judge the resulting handoffs by identity, each customer's constraint, and any requested variant emphasis.

| Customer brief | Canonical slug | Excerpt from the revised handoff |
|---|---|---|
| Give our neighborhood directory a Web 2.0 Gloss join button. Make it usable with a keyboard. | `web-2-gloss` | “Give ‘Join’ a 10px radius and a glossy blue gradient with a top-edge reflection.” The response used a native button and specified a visible keyboard focus outline. |
| Use swiss-international for a conference directory with lengthy speaker names. | `swiss-international` | “Let full names wrap and stack the metadata below them on narrow screens.” The names occupied the wider column of an asymmetric grid. |
| Give a beta aesthetic treatment to our invitation link for a community seed exchange, with space for a short label. | `web-2-gloss` | “Style the underlined ‘Get invite’ link as a glossy green pill with 10px horizontal padding and a brighter highlight on hover.” |
| For quiet-luxury, specify a compact textile care card. | `warm-minimalism` | “Set care instructions in warm charcoal on a matte cream card with subtle linen grain, 12px padding, and a thin taupe rule beneath the heading.” The response identified the redirect. |
| Use Outrun for a radio player for night-shift listeners. Keep the station control stable when the track changes. | `synthwave`, Outrun variant | “Place a static neon road grid converging on a distant horizon behind a dark control strip. Keep the station selector mounted in a fixed grid cell and update track metadata in a separate cell.” |

One read-only run on each package (Codex CLI 0.166.0, gpt-6.2-sol, low reasoning) selected all five identities and preserved the driving composition in both. At baseline (`1b037f9`), the index lacked Outrun and the application instructions also offered parent routing for Web 2.0 Gloss. The revised package makes those choices explicit in the installed lookup. The paired run demonstrates working handoffs, without establishing a change in model success rate.

### Release comparison (#342)

Pull requests and pushes to `main` check two releases. `make check` includes
the historical comparison. A separate CI step checks the latest stable catalog
because a section or name introduced later can disappear without breaking the
historical comparison.

Run these commands from the repository root with the validation dependencies
installed. Omit `--revision HEAD` to check uncommitted edits.

```sh
# In a shallow clone, fetch the historical release once.
git fetch --no-tags --depth=1 origin 7dc483829105af89edf7b8d75594d5fafbb7439c
python3 scripts/compare_catalog.py --revision HEAD
python3 scripts/compare_catalog.py --latest --revision HEAD
python3 -m pytest tests/test_catalog_compatibility.py -q
```

Only `--latest` performs release discovery. It uses an authenticated GitHub CLI
to read the [latest published release](https://github.com/alexiseverage/aesthetic-frontend-skills/releases/latest)
and fetches that catalog tag from the public repository at depth one in a shallow
checkout. It prints the tag and resolved commit. If lookup or fetch fails, check
`gh auth status`, network access and the published tag, then rerun the check.
An unavailable baseline exits with status 2. A compatibility break exits with 1.

For an offline replay, save both commit IDs from the report and use
`--baseline` and `--revision` once both commits are available locally.
This example compares the checked-out commit with `catalog-2026-12-29-3`.

```sh
python3 scripts/compare_catalog.py --baseline 6604bf56013feaf24443850cf801ddfae56e086c --revision HEAD
```

The original citation pilot compared the historical release `catalog-2026-12-29`
at `7dc483829105af89edf7b8d75594d5fafbb7439c` with
`ae26d1d898ad3269a5276c26483e5698365c8642`.
Both retained 498 eligible canonical entries and three redirects in
order, after the two permanent exclusions. Only the installed 1990s Minimalism and
Sanborn Fire Insurance Maps citations changed. No identity or section link broke.

Each test installation contains only the distributed skills. The five requests above
kept their owners. Juggalo selected Lot Choir, Thuggalo selected Hem Cipher and
Persona 5 Royal retained Persona's comic-panel emphasis. Moonlit Turnip had no match.
These tests read the index and open the selected files. Model response rates remain unmeasured. The section check covers ordinary Markdown headings in
the README and distributed skills.

A regenerated catalog alone can validate after losing a slug or moving a name.
The comparison fails those migrations, including a changed variant emphasis,
subset relationship or redirect target. Review any intended break separately.
Check discovery changes and changed guidance paths against the proposed edits.
Keep running `make check` for schema, name collisions and freshness.
