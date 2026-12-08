# Optional work and claim record

Copy the block into a research profile that needs an auditable link from source evidence to a design decision. Put the current synthesis first, keep the profile's existing sections and frontmatter, and add a dated note under Research Updates. The block is optional and versioned independently of the profile schema. The [Risograph profile](../../knowledge/aesthetics/risograph.md) shows a filled example.

Use an existing ledger's `artifact_id` for the underlying work and its `record_id` for an inspected view. List multiple views under the same work. Separate titled works on the same page can have different IDs with a page or item locator. Preserve unknown dates, attribution, process details and reuse terms as unknown. A research link alone grants no right to display or download a reproduction.

Use `Observed` for a viewable detail, `Measured` for a repeatable result from stated methods and conditions, `Documented` for a published claim with attribution, `Inferred` for your interpretation, and `Proposed` for a new design choice. Separate claims when their bases differ. Give a prevalence figure only when you can name its numerator, denominator and sample. An application art brief can illustrate a claim but contributes no historical evidence.

```markdown
## Current Synthesis — YYYY-MM-DD

Summarize the defining relationship, link to the work and detail that show it,
and state the strongest qualification. Name a valid exception or a conflicting case.

## Work and Claim Record (v1)

### Work title

- **Work ID:** `stable-work-id`. Maker and role. Date or range. Place. Medium or process. Edition or version. Collection or publisher.
- **Inspected view:** `stable-view-id`. Resolution or viewing conditions. Page, region, timestamp or state. Date accessed. [Original source](https://example.org/work) · [Inspected media](https://example.org/view)
- **Handling:** Work and reproduction credits. Rights holder, if known. Terms or permission source and date checked. Allowed uses and attribution. If unconfirmed, link and analyze only.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `stable-claim-id` · Observed | Name the relevant [work](#work-title) and view. State the visible detail. | State confidence and why. Link an exception or counterexample. |
| `stable-proposal-id` · Proposed | Translate the relationship into a task. Identify the original artwork or component and the evidence informing it. | Describe a check someone can repeat and the boundary of the claim. |
```
