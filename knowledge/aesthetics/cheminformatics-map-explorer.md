---
slug: cheminformatics-map-explorer
label: Cheminformatics Map Explorer
first_researched: "2026-06-16"
last_updated: "2026-12-08"
source: mixed
image_count: 10
evidence_level: limited
evidence_limitations: "Two originating projects, with live selection evidence from only the Chemiscope material examples."
new_aesthetic: false
aliases: ["chemical space explorer", "cheminformatics explorer", "molecule map UI"]
authoring_format: 1
---

# Cheminformatics Map Explorer

## Current Synthesis — 2026-12-08

Inspected 10 distinct interfaces or dataset views across 14 captures. The map can show measured variables, selected descriptors, a projection, a relationship network or a category hierarchy. Each uses position, color and detail in a different way. A stable named selection links the overview to the inspector. Keep the legend for each visual encoding and the scope of its data visible. Structure diagrams describe the selected entity. Plot axes, color scales, marker treatments and the placement of the detail area are design choices.

The sample concentrates on eight separately named functions in FlavorDB and two directly inspected inert-material datasets in Chemiscope. FlavorDB search forms, relationship and statistic views are adjacent workflows with different encodings. They do not individually validate detailed scatter-plot selection. [Previous research](cheminformatics-map-explorer/research-history-2026-06-16.md).

## Dimension Synthesis

| Dimension | Defining evidence | Application |
|---|---|---|
| Palette | The Chemiscope gradient encodes a named scalar property. FlavorDB category color and highlight have different meanings. | Assign separate visual channels to value, category and active state. |
| Type | Axis, unit and category labels sit near the graphic. Entity titles and selectors label details. | Spell out the current entity and put units with the associated value. |
| Texture | Crisp diagrams, faint plot grid lines, and dark outlines on selected markers. | Minimize grid noise and keep active state independently readable. |
| Shape | Points for individual structures or environments, boxes for ingredient categories, strokes for links or structures. | Keep the point shape distinct from the glyphs in the detail view. |
| Motion | The Zeolite structure slider updates the lattice and selected point. | Keep selection available in a static view and leave animated traversal optional. |
| Spatial | Overview and detail share one viewport in Chemiscope. FlavorDB also uses a separate linked detail page. | Preserve the active name, legend, and way back whenever width requires stacking. |
| Cultural markers | Chemical structures, unit-bearing scalar legends and explicitly named projection axes. | State exactly what each coordinate or structure depicts and where its values come from. |

## Image Descriptions

The Visual Search screenshots are four views of one workflow. A live Zeolite selection sequence groups its two states under one work ID. The records give the source page, gallery choice or actual asset and note what each encoding supports.

## Analysis

Color in Chemiscope represents the property selected for the map and has a visible range. A larger marker with an outline and a repeated structure or atom number identifies the active selection. In FlavorDB, a treemap leads from an ingredient category to a link and a separate detail page. The current control, named entity and representation should therefore remain legible independently. The [FlavorDB authors' paper](https://academic.oup.com/nar/article/46/D1/D1210/4559748) and [Chemiscope panel guide](https://chemiscope.org/docs/getting-started/panels.html) document the distinct component roles that surround these observed views.

## Connections

High-Performance HMI shows operational status under changing conditions. These maps support comparing records and interpreting named encodings. A plain catalog table can provide the same detail destination as the map while allowing the map to support pattern discovery.

## Application Review

Reviewed a fictional ceramics museum map alongside its record list. The task was to select `Body 07 · Stoneware` and distinguish its category from the chart's measured surface reflectance in percent. The wireframe initially marked selection with the same hue used by the reflectance scale. The revision uses a ring, a text label reading `Selected: Body 07`, and a link to the detail in a persistent list. Walking the map-to-inspector and list-to-inspector routes in reading order yields the same name, collection category and reflectance unit. This is a wireframe review plus the real Zeolite keyboard-slider observation, with browser accessibility and cross-device research outstanding.

## Work and Claim Record (v1)

### FlavorDB Visual Search

- **Work ID:** `flavor-map`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-map-01` · Still. 1636×848, category overview. Equal-style rectangles encode categories through labels and a blue gradient. A small scale appears above the grid. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/visual_search.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.
- **Inspected view:** `flavor-map-02` · Still. 1616×789, Dairy drill-down. The same rectangular layout changes from named categories to named dairy items. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/visual_search_dairy.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.
- **Inspected view:** `flavor-map-03` · Still. 1619×779, Butter tooltip. The selected tile exposes a small tooltip with a text link for the named ingredient. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/visual_search_butter.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.
- **Inspected view:** `flavor-map-04` · Still. 1599×1665, linked Butter detail. The detail title names the ingredient and the source, with a row-oriented list of associated records below. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/visual_search_butter_details.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Flavor Network

- **Work ID:** `flavor-network`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-network-01` · Still. 1831×1831, highlight view. A circular ingredient layout leaves empty spaces between groups. Saturated connections from the active region stand out against many pale lines. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/flavor_network.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Flavor Molecules Search

- **Work ID:** `flavor-molecular-search`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-molecular-search-01` · Still. 1595×1140, query form and drawing panel. A line drawing editor occupies the right side. The left form lists filter labels and a separate action; each system has its own controls. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/molecular_search.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### FlavorDB ingredient search

- **Work ID:** `flavor-entity-search`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-entity-search-01` · Still. 1577×981, entity search results. A labeled input form and result table identify beverage ingredients by row and separate their categories from source names. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/entity_search.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### FlavorDB natural source search

- **Work ID:** `flavor-source-search`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-source-search-01` · Still. 1567×585, source search results. Visible result columns link a named ingredient entity to a natural source. The result count sits above the table. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/natural_source_search.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Flavor Pairing

- **Work ID:** `flavor-pairing`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-pairing-01` · Still. 1663×3743, parsnip pairing view. Named ingredient context appears above a ranked table and a wide horizontal graphic. Headings preserve the two different ways to read related records. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/flavor_pairing.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### FlavorDB category scatter chart

- **Work ID:** `flavor-molecular-stats`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-molecular-stats-01` · Still. 1438×661, natural flavor molecule statistics. The chart labels the x-axis as logarithmic and adds a numeric purple scale above bubbles. The map axes and the scale are separate regions. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/molecular_stats.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### FlavorDB ingredient count chart

- **Work ID:** `flavor-entity-stats`. FlavorDB project, Complex Systems Lab, IIIT Delhi. Author-maintained guide to the research tool published in Nucleic Acids Research, 2018 issue; screenshot date unspecified.
- **Inspected view:** `flavor-entity-stats-01` · Still. 1007×513, category pie chart. A colored legend names the categories while an active slice has a text tooltip with its name, count, and proportion. Accessed 2026-12-08. [Source](https://cosylab.iiitd.edu.in/flavordb/how_to_use) · [Inspected view](https://cosylab.iiitd.edu.in/flavordb/static/images/entity_stats.png)
- **Handling:** Link and analyze only. Separate reproduction maker uncredited in this record; see the named work credit and delivery source above. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Amorphous Silicon with Density of State

- **Work ID:** `chem-silicon`. Chemiscope developers / COSMO group, EPFL. Public material example, browser capture v1.1.1-15-ge89beaf, December 2026.
- **Inspected view:** `chem-silicon-01` · Interactive. 1320×1000 live viewer, Examples → Amorphous Silicon, initial atom view. A labeled scalar color bar sits beside a 2D projection. The selected marker has a dark outline and the atom viewer dims surrounding structure. Accessed 2026-12-08. [Source](https://chemiscope.org/) · [Inspected view](https://chemiscope.org/)
- **Handling:** Link and analyze only. Chemiscope developers / COSMO group, EPFL published the inspected interface. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Atlas of Zeolite Environments

- **Work ID:** `chem-zeolites`. Chemiscope developers / COSMO group, EPFL. Public material example, browser capture v1.1.1-15-ge89beaf, December 2026.
- **Inspected view:** `chem-zeolites-01` · Interactive. 1320×1000 live viewer, Examples → Zeolites, first captured state. A 3D plot separates axis labels and a unit-bearing gradient from a linked lattice display. Selected structure 493 and atom 16 are visible below the detail panel. Accessed 2026-12-08. [Source](https://chemiscope.org/) · [Inspected view](https://chemiscope.org/)
- **Handling:** Link and analyze only. Chemiscope developers / COSMO group, EPFL published the inspected interface. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.
- **Inspected view:** `chem-zeolites-02` · Interactive. 1320×1000 live viewer, Examples → Zeolites, advance the focused Structure slider by one. The Structure value changes from 493 to 494 while Atom stays 16. The highlighted location and lattice presentation both change; the property color scale stays labeled. Accessed 2026-12-08. [Source](https://chemiscope.org/) · [Inspected view](https://chemiscope.org/)
- **Handling:** Link and analyze only. Chemiscope developers / COSMO group, EPFL published the inspected interface. Reproduction permission terms unconfirmed as of 2026-12-08. Display, cropping, offering a download and production reuse are uncleared.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `different-legends` · Observed | `chem-silicon-01`, `chem-zeolites-01`, and `flavor-entity-stats-01` label scalar and categorical legends differently. | High in these examples. Color choices are dataset settings. |
| `selection-has-identity` · Observed · Timed | `chem-zeolites-01` and `chem-zeolites-02` show the initial state and the view directly after one Right Arrow press in the focused Structure slider. | High for the public example; other controls and assistive technologies need separate testing. |
| `drill-down-uses-labels` · Observed | `flavor-map-02`, `flavor-map-03` and `flavor-map-04` visibly identify a category, an ingredient link and a detail page. | High in the author's published stills; keyboard reachability of the hover link was not tested. |
| `selection-independent-of-color` · Proposed | Preserve the active name and a separate graphic emphasis in the ceramics map and a matching list. | Checked by following the two wireframe routes. |

## Research Updates

- 2026-12-08: Inspected the published FlavorDB workflows and live Chemiscope material examples, separated map encoding and structure views, and checked the installed guidance against an original ceramics task.
