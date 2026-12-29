# Which take will play offline?

In #321, a sound librarian has two recordings with the same long title. The visitor wants **take 9, 04:15**, leaving take 7 alone. Can the designer keep the selected take, duration and action together when the title wraps? Could a reader still tell which direction the designer used in monochrome with no photographs or logos?

| Entry and held-out brief | Baseline handoff | Candidate handoff | Trial words | Decision |
| --- | --- | --- | --- | --- |
| [Ivy League Prep](ivy.txt) | [First](ivy-base.txt) | [First](ivy-candidate.txt) | [1,324 → 1,328 (+4)](ivy.patch) | Keep |
| [Palm Beach Prep](palm.txt) | [First](palm-base.txt) · [Repeat](palm-base-repeat.txt) | [First](palm-candidate.txt) · [Repeat](palm-candidate-repeat.txt) | [1,367 → 1,372 (+5)](palm.patch) | Defer |
| [Mermaidcore](mermaid.txt) | [First](mermaid-base.txt) · [Repeat](mermaid-base-repeat.txt) | [First](mermaid-candidate.txt) · [Repeat](mermaid-candidate-repeat.txt) | [1,400 → 1,402 (+2)](mermaid.patch) | Defer |
| [Princesscore](princess.txt) | [First](princess-base.txt) | [First](princess-candidate.txt) | [1,380 → 1,385 (+5)](princess.patch) | Keep |

## Prep

**Ivy League Prep.** Both replies resolved Ivy style to `ivy-league-prep` and preserved the pale sporting emphasis. In [IV01 and IV04](../../../../knowledge/aesthetics/ivy-league-prep.md) the Museum at FIT shows narrow piping against matte navy and a burgundy-edged cream letter sweater. The museum published these views. The makers remain unconfirmed. Both proposals used a broad quiet field and aligned figures, distinct from the dense pictorial resort print of Palm Beach Prep. The candidate specified paired burgundy rules around the wrapped row. The baseline already supplied a double border, written selection, duration and take number under the full title, separate keyboard focus and a take-specific save action. Keep the current text. The added rules change the finish without resolving a missed decision.

**Palm Beach Prep.** Print-led resort prep resolves to `palm-beach-prep`. The club sports emphasis matters because either prep direction can accommodate sport. In [PB25](../../../../knowledge/aesthetics/palm-beach-prep.md#pb25--par-1972), Suzie Zuzek drew the clubs and numbered flags into the print. PB01 shows large and small blossoms sharing a field. PB33, a separate Lilly Pulitzer publication, shows pale trim against lively patterns. The first pair distinguished that relationship from Ivy’s ordered stripes and columns. The candidate cropped the repeat to a headband. It left unclear whether both scales of drawing survive the crop. Both already kept the checked control, take and duration legible in the specification.

In the repeat handoff the headband retained both motif scales. The baseline still grouped all the same information, placed Save below the selection and explicitly kept that selection after failure. The second candidate left that last point implicit. The first candidate named an ID and URL for storage but left audio caching ambiguous. Defer the crop rule. Reopen if a narrow implementation loses the contrast of large motifs with tiny fillers or compromises the writing surface.

## Fantasy

**Mermaidcore.** Both pairs resolved Mermaid aesthetic to `mermaidcore`, kept the ivory and gold emphasis and distinguished marine adornment from Princesscore’s gathered edges. [SIMKHAI’s Monet Clutch, ME24](../../../../knowledge/aesthetics/mermaidcore.md#me24--monet-clutch) has a ribbed fan and flat base. ME26 uses a pearly spiral. Treat the common base in the candidate comparison as one fan construction. It does not govern the spiral or beaded alternatives.

Both candidates shortened ribs above opaque labels. The baselines already grouped the wrapped title, take and duration. Both also retained selection after failure, which the candidates left implicit. The first candidate mentioned caching only an ID. Only on repetition did it explicitly cache the audio and put the duration in the Save action. Defer. Revisit the fan layout if ribs actually intrude on wrapped text, retaining the other constructions and recovery instructions.

**Princesscore.** Fairytale princess aesthetic mapped to `princesscore` and both proposals preserved the saturated red emphasis. In [Teuta Matoshi’s Cerise Queen Gown, PR12](../../../../knowledge/aesthetics/princesscore.md#pr12--cerise-queen-gown), two broad side panels flank a narrow center. PR16 has a broad train. The candidate moved gathers below the choices on phones. That is a plausible proposal. Both already separated ceremonial folds from radiating shell ribs, stacked take information under full names and retained selection on failure. Keep. The relocated fabric added no clear benefit for identifying take 9. Both replies leave the storage of actual audio ambiguous. The reported white-on-red ratios (6.28 and 6.94) and baseline gold-on-cream ratio (3.89) reproduced to two decimals for the proposed solid colors.

A second reviewer independently compared both Palm Beach and Mermaidcore pairs and the Princesscore pair. We agreed that the extra framing instructions changed the treatment without a reliable improvement in identifying and saving the correct recording.

## Nine shared passages

The [pilot](../shared-prose/README.md) found that a persistent grouping cue could help readers follow a wrapped label to the details it owns. Here the risk is saving the wrong recording when the titles match. The test asks whether a more precise instruction for reflow protects the relationship among ornament, take number, duration and selection.

The nine shared passages in each baseline total 362 words. Each candidate replaces only the opening two sentences of the shared responsive paragraph. The other eight passages and the rest of that paragraph stayed available in every installation. The [inventory](../../../../docs/research-inventory.md) flags shared wording for review. Repetition alone cannot tell us which instructions a reader could safely lose.

| Passage | Review across the four entries |
| --- | --- |
| Connotation | Keep. A handoff needs to distinguish the contemporary web proposal from evidence about clothing, textiles or accessories. |
| Buttons, cards and fields | Keep. Opaque surfaces and written states keep print, shine, stripes and folds away from labels. Preserve persistent labels, focus outlines and inline errors. |
| Dividers, links, dialogs and feedback | Keep. Each project needs named controls, underlined links, focus return and Escape where applicable, and live status text independent of ornament. |
| Responsive layout | See the four decisions above. Retain 44px targets, 16px form text, wrapping for long labels and errors, and named scrollers. |
| Flags | Keep. No sample supports automatic dark variants or a claim about present popularity. |
| Generic themed components | Keep. Without a photograph or logo, look for tailoring, print and trim, ribbed shells or gathered volume in the controls and composition. |
| Historical overclaim | Keep. The objects cannot establish timing, keyboard behavior or screen dimensions. |
| Source copying | Keep. Use original lettering, prints and forms. A publication credit conveys no reuse rights. |
| Inaccessible states | Keep. Color, sheen and motion can disappear. Targets, selected state and announced errors must survive. |

## Installation and checks

On 2026-12-29 each run started from [d4730fe](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/d4730feba86cfca7ca488f35326c1152dcf0d1ce). For the trial copies only, omit the two `RESEARCH_EXEMPTIONS` paths before copying entry files, omit matching rows from the local index and filter the manifest entries by slug. Leave generated summary headers alone and outside the comparison. Apply only the linked entry patch to the candidate package with `git apply --unidiff-zero`. Use [prepare.sh](../../prepare.sh) for a fresh project per run, move the three starter files outside the project and commit that clean fixture. Feed the linked brief on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` in each project. Replies here normalize trailing whitespace.

Codex CLI 0.166.0 reported `gpt-6.3-astra` and effort `none`. The logs show project Literacy and Application reads, index lookups and both requested entries. The runner had no project research or previous answers. Every installation remained clean. Across the 498 eligible canonical entries and three redirects, the manifest records and index rows matched. Each baseline matched the original eligible entry files. Only the target entry changed in each candidate, with identical front matter. Word counts split the entire installed Markdown file on whitespace.

These are handoff judgments. Saving an identifier or URL alone does not store playable audio. Require actual offline playback of take 9 and a check that take 7 was untouched before treating any implementation as successful. No installed text or interaction changed. Keyboard paths, actual label fit, screen reader output and offline playback were not exercised. Each installed entry retains its original word count, local font fallbacks and reduced-motion instructions. No research, metadata or provenance changed. Revert this review commit to withdraw the trial materials alone.

Separate repository checks passed. `make check` verified strict validation, generated artifact freshness and 223 tests. `skills add . -l --full-depth` found all three skills. The four trial patches passed `git apply --check --unidiff-zero`.
