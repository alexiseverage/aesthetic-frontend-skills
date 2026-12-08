---
slug: cpu-flame-graphs
label: CPU Flame Graphs
first_researched: "2026-11-30"
last_updated: "2026-11-30"
source: directly inspected software, diagrams, and archival artifacts
image_count: 12
evidence_level: standard
new_aesthetic: false
aliases: ["Sampled CPU flame graphs"]
---

# CPU Flame Graphs

## Scope and classification

CPU stack samples are aggregated by calling context. Frame width encodes inclusive sample count and height above the root encodes stack depth.

## Source / Evidence Links

The [artifact ledger](cpu-flame-graphs/media-ledger.json) identifies the inspected work, source, version and observations for each example.

## Direct Media Audit

12 qualifying independent works. Alternate exports of the same sampling workload were excluded. Several profiles use the same renderer. Different recorded workloads support geometry claims more strongly than they support a universal palette.

## Dimension Synthesis

**Palette.** Use a limited warm family or meaningful language colors. The most saturated frame need not be the widest. See Mixed-mode Node workload, Vert.x mixed-mode workload. Moderate confidence in this interpretation.

**Type.** Place function labels inside frames and supply full names in a separate readout for narrow rectangles. See Bash shell workload, Java TCP workload, Linux exec workload. The sampled artifacts support this reading.

**Texture.** Flat abutting colored rectangles reveal a skyline of shelves, plateaus and slender towers. This is application guidance inferred from the documented operation. Moderate confidence in this interpretation.

**Shape.** A child fits within its parent's horizontal extent. Self samples can leave part of a parent uncovered. See Bash shell workload, Java TCP workload, Linux exec workload. The sampled artifacts support this reading.

**Motion.** User-directed zoom expands a subtree. Search can mark multiple depths while counting matching samples once. See Clojure evaluator profile, Gregg search demonstration. Moderate confidence in this interpretation.

**Spatial.** Group the same call path horizontally and grow deeper frames upward. Horizontal placement does not encode elapsed time. See Bash shell workload, Java TCP workload, Linux exec workload. The sampled artifacts support this reading.

**Cultural markers.** Report the sampling unit, total count and denominator used for a percentage. See Bash shell workload, Java TCP workload, Linux exec workload. The sampled artifacts support this reading.

## Image Descriptions

- **Bash shell workload.** The broad reader_loop foundation supports narrower execution blocks including execute_while. Repeated functions occupy distinct frames along different paths. [Original](https://www.brendangregg.com/FlameGraphs/cpu-bash-flamegraph.svg)
- **Java TCP workload.** A very wide shallow branch follows the same thread before splitting; its flat roof is conspicuous beside the taller irregular clusters. [Original](https://www.brendangregg.com/FlameGraphs/cpu-java-ttcp.svg)
- **Linux exec workload.** Fork, exec and page-fault paths occupy neighboring regions. The grouping follows stack ancestry through the lower levels. [Original](https://www.brendangregg.com/FlameGraphs/cpu-linux-execs.svg)
- **Linux tar workload.** The readdir and status calls occupy different shelves. The widths of their higher-level callees fit inside the parent rectangles. [Original](https://www.brendangregg.com/FlameGraphs/cpu-linux-tar.svg)
- **Linux TCP send workload.** A wide iowrite16 plateau contrasts with slender towers; there is no time ruler across the field. [Original](https://www.brendangregg.com/FlameGraphs/cpu-linux-tcpsend.svg)
- **Mixed-mode Node workload.** Aqua JavaScript builtin regions rise among warm-colored runtime frames. Names disappear where rectangles are too narrow. [Original](https://www.brendangregg.com/FlameGraphs/cpu-mixedmode-node.svg)
- **Vert.x mixed-mode workload.** Green Java bands form a tall common trunk below a narrower warm-colored kernel tower. [Original](https://www.brendangregg.com/FlameGraphs/cpu-mixedmode-vertx.svg)
- **MySQL query workload.** The dispatch base splits into filesort and do_select branches. Their relative widths remain readable where labels clip. [Original](https://www.brendangregg.com/FlameGraphs/cpu-mysql-updated.svg)
- **QEMU paired workload.** A wide vcpu_enter_guest shelf dominates one part of the sample area with smaller differently shaped adjacent paths. [Original](https://www.brendangregg.com/FlameGraphs/cpu-qemu-both.svg)
- **DTrace workload.** Pathname lookup and open paths split into progressively narrower leaves above the wide common base. [Original](https://raw.githubusercontent.com/brendangregg/FlameGraph/master/example-dtrace.svg)
- **Clojure evaluator profile.** A deep sequence of evaluator calls forms a long common trunk. Compressed labels at the fringes preserve their frame widths. [Original](https://stepien.cc/~jan/flames-01.svg)
- **Gregg search demonstration.** A search for tcp_send highlights matching frames in the original interactive SVG and reports 59.3 percent matched. The chart retains its total-width reference. [Original](https://www.brendangregg.com/blog/images/2015/flamegraph_search.svg)

## Analysis

Adding inclusive ancestor and child counts inflates search results; a time axis would imply a different chart. Report the sampling unit, total count and denominator used for a percentage.

## Connections

Inspect sampled image export, zoom into a hot subtree and search for shared calls. See the [canonical entry](../../skills/aesthetic-literacy/aesthetics/cpu-flame-graphs.md) for related systems and implementation guidance.

## Research Updates

2026-11-30 — Initial corpus and application study. Several profiles use the same renderer. Different recorded workloads support geometry claims more strongly than they support a universal palette.
