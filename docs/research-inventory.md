# Research inventory

## Current research queue

From the repository root, run the editorial inventory for the checked-out commit. It excludes the permanent exceptions before counting and ignores uncommitted edits.

```sh
python3 scripts/research_inventory.py --editorial --revision HEAD > current.json
```

Read `revision`, `counts.research_queue` and `queue` together. For each queued slug, check `stated_limitation`, `review` and `recommended_next_step` in `entries`. For example, at the [2026-12-29 release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c) only [Lotto](../knowledge/aesthetics/lotto.md#direct-media-audit) remained in the queue. The inherited count and rating alone cannot resolve that review.

## Original audit — 2026-12-08

Run the inventory from a checkout that includes the inventory script and the catalog revision you want to examine. It reads the committed manifest, research profiles, and ledgers for that revision and prints JSON. The default revision is `HEAD`.

```sh
python3 scripts/research_inventory.py --revision 5be22c30c3ad4587174b5c0bd388a52b2a5424da > research-inventory.json
```

For a shallow clone, fetch the audit commit first with `git fetch --no-tags --depth=1 origin 5be22c30c3ad4587174b5c0bd388a52b2a5424da`.

The audit revision contains 426 canonical entries, one redirect, 77 limited profiles, 101 checked ledgers, and 76 entries in the research queue. The [approved backlog](research-inventory-baseline.json) records the original next step and ticket for each of those 76 entries. Keep that file as the initial triage record. [Audit commit](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/5be22c30c3ad4587174b5c0bd388a52b2a5424da)

- `declared_artifact_count` and `stated_limitation` come from the research profile. `ledger` reports the checker’s count, modalities, and validation errors for a committed JSON ledger. A `null` ledger field means the inventory found neither supported ledger path. Cited Markdown research can support a profile without a JSON ledger.
- `editorial_signals` mark phrases and headings for review, including in older passages. `rights_review` records the work needed before displaying or reusing selected media. Check reproduction credit and terms for the specific use.
- `queue` lists the slugs that still need research or a first review of a limited profile. Consult `review` and `recommended_next_step` on the corresponding canonical entries. Sources link to the selected commit and, where applicable, the published research ticket.

Xlyk remains a canonical, discoverable entry with guidance available to Apply and eligible for a future wiki entry. The inventory retains its declared zero and limited evidence level, and the permanent exemption leaves its research queue and editorial work fields empty. Any separate choice to use an asset still requires permission for that use. [Xlyk catalog entry](../skills/aesthetic-literacy/aesthetics/xlyk.md)

[PROBNAYA](../skills/aesthetic-literacy/aesthetics/probnaya.md) has the same permanent exemption and eligibility. Its profile counts the laboratory website once across all inspected views. The original audit totals below describe their pinned revision.

## Editorial review for [#289](https://github.com/alexiseverage/aesthetic-frontend-skills/issues/289)

Use `--editorial` to reproduce the [2026-12-28 baseline](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/1d0000a89db8485698b84c9e6506c3d5fd7572b4). It excludes permanent exceptions before reading profiles, ledgers or installed copy and before computing any totals. The original command and historical triage remain unchanged. In a shallow clone, also fetch the reviewed revision with `git fetch --no-tags --depth=1 origin 1d0000a89db8485698b84c9e6506c3d5fd7572b4`.

```sh
python3 scripts/research_inventory.py --editorial --revision 1d0000a89db8485698b84c9e6506c3d5fd7572b4 > reviewed.json
python3 scripts/research_inventory.py --editorial --revision HEAD > working.json
```

The first working checkout for [#290](https://github.com/alexiseverage/aesthetic-frontend-skills/issues/290) was the reviewed commit itself. Both reports were identical. Of 498 eligible canonical entries, the fixed cohorts cover 73 distinct entries. The seven copy repairs overlap six of the 12 research cases and one of the 46 synthesis reviews. The other 15 entries share nine passages totaling 362 words.

- `editorial.cohorts` lists the reviewed slugs present at the selected revision. Use `editorial.counts` for cohort sizes, their distinct union and the current finding counts. Compare `queue` and each entry’s `review` separately to see live dispositions.
- `editorial.findings` locates installed passages by slug, section and excerpt. The reviewed revision has 42 malformed dimension paragraphs, seven exact adjacent duplicate comparisons, seven stray CSS passages and seven `.,` joins. Either broken join in a dimension flags that paragraph once. Use the entry’s `sources.canonical` link to inspect the context.
- `editorial.shared_passages` groups identical non-code prose lines of at least 15 whitespace-separated words across entries, including list items. Compare each group’s `slugs` with `editorial.cohorts.shared_prose` to isolate the nine passages. Shared accessibility safeguards can be intentional. In the research profiles, 44 synthesis cases carry the `legacy-percentage-heading` signal under `editorial_signals`. Check dated corrections before drawing conclusions.

These are advisory observations. They trigger no edits, publication decisions or failure thresholds. Tests reproduce the reviewed numbers at the pinned commit only. For later comparisons, record both revisions and explain changes in the affected passages or reviews.

## Record a reviewed disposition

Save the review as `knowledge/aesthetics/<slug>/research-disposition.json`. Commit it with the supporting profile or research notes and run the inventory at the resulting commit. The current revision’s review takes precedence over the approved baseline. Rerunning the same revision returns the same results regardless of working-tree edits.

```json
{
  "disposition": "documented-limitation",
  "rationale": "The archive preserves thumbnails but no readable views of the controls.",
  "remaining_work": "Revisit if a legible release archive becomes available."
}
```

Use `research` to keep an active research item in the queue. Use `synthesis` or `rights-review` when that work is still due. Use `documented-limitation` when the review can close with a recorded limit and residual work. Use `no-further-action` with `"remaining_work": null` when the review leaves no follow-up. These dispositions remain visible on the inventory entry after it leaves the research queue. A changed evidence level alone leaves an approved research ticket open until a reviewed disposition is recorded.


## December 2026 rollout review

**Historical snapshot at [2026-12-08 · bfe46cc](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/bfe46cc0e00623e003a8b5a8f806428503d38124).** The totals and dispositions below describe that checkout. For later work, run the [current research queue](#current-research-queue) command. The editorial report omits permanent exceptions, so its canonical total has a different scope.

The [pinned audit](research-inventory-baseline.json) assigns 76 research tickets. The reviewed catalog contains a committed disposition for all 76. Of these, 73 document an evidence limit and three identify rights review as the next step. All four [media count differences](media-count-reconciliation.md) reconcile against the checked ledgers.

The same inventory matches all 349 standard profiles to their original cohorts and reads their committed rationales. Reviewers assessed defining evidence for the 86 profiles with 10–29 declared works and screened the 263 profiles with at least 30 works for supported guidance and reuse. [Batch 1](standard-profile-review-231.md) · [Batch 2](https://github.com/alexiseverage/aesthetic-frontend-skills/pull/240) · [Batch 3](standard-profile-review-233.md) · [Batch 4](standard-profile-review-234.md)

| Reviewed disposition | Originally limited | Standard, 10–29 declared works | Standard, 30+ declared works |
| --- | ---: | ---: | ---: |
| Documented limitation | 73 | 39 | 33 |
| No further action | 0 | 21 | 52 |
| Research | 0 | 12 | 0 |
| Synthesis | 0 | 12 | 34 |
| Rights review | 3 | 2 | 144 |
| Total | 76 | 86 | 263 |

Twelve standard profiles retain evidence questions in the research queue. The synthesis and rights dispositions record individual next steps on the associated entries. The catalog has 426 canonical entries and one redirect. Xlyk remains canonical, with a declared count of zero, available to Application and future wiki editors, and exempt from remediation.

The installed-skill comparisons preserve briefs, patches, handoffs and rendered or documented browser results. Read their findings to see which improvements held under the tested conditions and which layouts needed another pass. [Y2K](../tests/workflow-pilot/y2k-probe.md) · [Queer Nightlife Ephemera](../tests/workflow-pilot/queer-nightlife-venue-register.md) · [Risograph](../tests/workflow-pilot/risograph-fit.md) · [Split-Flap Departure Boards](../tests/workflow-pilot/split-flap-dispatch.md) · [Classic Ray-Traced CGI](../tests/workflow-pilot/raytrace-label.md)

The portable Risograph preview verifies the reader path separately. It includes a display-cleared equipment photo, link-only works and an original diagram, with captions, alt text, a traceable claim and a correction route. [Preview instructions and checks](wiki-preview/README.md)
