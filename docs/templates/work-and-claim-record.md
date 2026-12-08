# Work and claim record, version 1

For a new or substantively revised profile, add `authoring_format: 1` to its YAML frontmatter and copy the block below. Put the current synthesis first, keep the other sections and add a dated note under Research Updates. The synthesis date should fall within the profile’s research dates and have a corresponding update entry. [Contributor checks](../authoring-format.md) · [Filled profile](../examples/risograph-authoring/profile/risograph.md)

Use an existing ledger’s `artifact_id` for the underlying work and its `record_id` for an inspected view. Mark each view as `Still`, `Playable`, `Interactive` or `Source text`. List multiple views under the same work. Separate titled works on the same page can have different IDs with a page or item locator. Preserve unknown dates, attribution, process details and reuse terms as unknown. Record display, crop, download and production reuse decisions separately.

Use `Observed` for a viewable detail, `Measured` for a repeatable result with stated methods and conditions, `Documented` for an attributed account, `Inferred` for your interpretation, and `Proposed` for a new design choice. Split claims when their bases differ. In evidence claims, cite the exact inspected view IDs in backticks. Add ` · Timed` after the basis when making claims about duration, order, rest or other behavior over time. Give the interval and playback conditions in the record and point to a playable or interactive view. For prevalence, add ` · Prevalence` and write the count and sample in the form `12/30 in the annotated train poster sample`. Only report the scope justified by that sample. An original application asset adds zero historical works.

```markdown
## Current Synthesis — YYYY-MM-DD

Summarize the defining relationship, link to the work and detail that show it,
and state the strongest qualification. Name a valid exception or a conflicting case.

## Work and Claim Record (v1)

### Work title

- **Work ID:** `stable-work-id`. Maker and role. Date or range. Place. Medium or process. Edition or version. Collection or publisher.
- **Inspected view:** `stable-view-id` · Still. Resolution and framing. Page or region. Date accessed. [Original source](https://example.org/work) · [Inspected media](https://example.org/view)
- **Handling:** Work and reproduction credits. Rights holder, if known. Terms or permission source and date checked. Allowed uses and attribution. If unconfirmed, link and analyze only.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `stable-claim-id` · Observed | Name the [work](#work-title) and exact `stable-view-id`. State the visible detail. | State confidence and why. Link an exception or counterexample. |
| `stable-proposal-id` · Proposed | Translate the relationship into a task. Identify the original artwork or component and the evidence informing it. | Describe a check someone can repeat and the boundary of the claim. |

## Research Updates

- YYYY-MM-DD: Summarize what changed. Point to any correction and the finding it supersedes.
```
