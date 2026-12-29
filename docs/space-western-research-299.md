# Space Western evidence review (#299)

Starting at `b136540`, [the research change](https://github.com/alexiseverage/aesthetic-frontend-skills/commit/2417e1aedc15ec1aef3b958619a6680cb81e163b) updates one [profile](../knowledge/aesthetics/space-western.md), its [review](../knowledge/aesthetics/space-western/research-disposition.json) and a reader test. Revert `2417e1a` to withdraw those three together. The July copy and catalog metadata remain available independently.

The old reader test case was a specific failure. A reader met unsupported estimates before finding any located view. The new first section links a service bay, a ramp, a cockpit and two exceptions. The [audit](../knowledge/aesthetics/space-western.md#direct-media-audit) reconciles the 51 full stills to 30 distinct works. Both media checkers agreed on that count, with zero unresolved matches. The same-franchise comparison is useful for holding the vessel constant, but 24 Star Wars works limit generalization. The [dispatch proposal](../knowledge/aesthetics/space-western.md#connections) still needs a separate design trial. The review remains open to new continuous scenes or independent productions.

## Verification

- The reader test failed on the July profile and passed on the revision. Strict validation with `--require-authoring-format` passed. The repository check covered generated files, and local full-depth discovery found Literacy, Application and Audit.
- The committed editorial inventory (`scripts/research_inventory.py --editorial --revision REV`) changed the Space Western record from ten declared works and a research request to thirty with a documented limitation and reopening condition. The evidence level remains standard.
- Repeated the [isolated install comparison](current-synthesis-301.md#checks) at `b136540` and `2417e1a`. Both permanent exceptions were omitted before comparison. All 498 eligible canonical files and three redirects matched byte for byte. The ordered manifest entries and 537 retained index lines matched as well. Installed word change was zero. No agent or render improvement is claimed.
