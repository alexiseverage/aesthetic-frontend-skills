# Kidcore and object organization (#306)

The starting revision was `9b5fb6e8c5504dbdae7aff351add2e14ced91a71`. The [profile](../knowledge/aesthetics/kidcore.md), [disposition](../knowledge/aesthetics/kidcore/research-disposition.json) and [reader checks](../tests/test_kidcore_research.py) are one research change. Revert that change and this report together to roll back #306.

## Decision

[The sticker sheet](../knowledge/aesthetics/kidcore.md#spring-stickers) groups things to collect. [A counting toy](../knowledge/aesthetics/kidcore.md#counting-red-panda) gives a sequence without compartments. Both offer a way to make a childhood activity recognizable. Ordinary packaging also sorts parts, a single icon can carry the name, and a fashion designer can claim it. The [color comparison](../knowledge/aesthetics/kidcore.md#analysis) shows how a similar amount of strong color can frame a performer’s face, mark a wearer’s accessories or surround a prized toy.

Document the limitation. One discovery network and eight character sheets from one account limit the comparison. Reopen with independent makers showing the same pieces in play and in an outfit. Compare readings with and without captions. Neither timing nor any installed change follows from this review.

## Checks

- The reader test failed at the starting revision. Both reader checks and strict `--require-authoring-format` validation passed after revision.
- Both media audits returned 35 qualifying works from 51 still views, with nine additional views in eight groups and seven comparison or excluded works. [The reconciliation](../knowledge/aesthetics/kidcore.md#direct-media-audit) retains the original ten leads separately. Standard evidence now rests on the 35.
- For the [isolated comparison](current-synthesis-301.md#checks), exclude permanent exceptions first and select Kidcore alone. Run `tests/workflow-pilot/prepare.sh` separately at the start and at `61c8eb8`. Both installs gave the identical 945-word file, manifest record and index line. Zero words changed. Repository checks and skill discovery run on the integration batch.
