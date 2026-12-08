---
slug: high-performance-hmi
label: High-performance HMI
first_researched: "2026-06-16"
last_updated: "2026-12-08"
source: Honeywell ASM, ABB, Emerson and Inductive Automation case materials
image_count: 14
authoring_format: 1
evidence_level: limited
evidence_limitations: "Fourteen qualifying works, including vendor and lab examples; the 30-work target, matched operating-state coverage and independent field verification remain open."
new_aesthetic: false
aliases: ["HP HMI", "High Performance SCADA", "high-performance SCADA graphics", "process-operator graphics", "operator-centered industrial UI"]
---

# High-performance HMI

## Current Synthesis — 2026-12-08

High-performance HMI names an operator-interface design practice. Its most transferable visual relationship is between a readable, comparatively quiet view of routine variation and stronger, localized cues when something warrants attention. At Ashley Valley, the Oxidation Ditch view places triangles and short traces beside repeated vertical bands, while two red fields stand out on a subdued diagram. The HFES study shows the routine and outside-band states of the same qualitative shape. The Marathon Detroit slide deck gives blue a low-priority alarm role, while the ABB and Emerson examples use blue for measurements or traces. Gray is a common way to subordinate the field. Gray alone supplies neither a reference range nor a way to locate a change.

Color can serve several jobs in the same display. At Castle & Key, the operator-requested teal field sits behind muted equipment and small red-orange attention cues. In the older NOVA and Monterey comparators, stronger hues spread over more routine graphics. The fourteen qualifying works span attributed deployments, a laboratory study and vendor examples. Much of this record is vendor-selected and comparison footage is edited. Exact palettes, on-screen color calibration, timing, accessibility of the original systems and production-state behavior remain unresolved.

## Source / Evidence Links

- The early human-centered branch is documented in Errington and colleagues' [2005 NOVA Chemicals evaluation](#nova-joffre-human-centered-interface). The authors date the consortium's AEGIS prototype to 1996 and its adoption and extension at Joffre to 2000. This is an account of a line of practice, with no claim about a first use of the name.
- Reising and Bullemer discuss the 2001 and 2013 editions of the ASM Consortium's display guidelines and explain the misunderstanding that the discipline amounts to graphics restyling. The paper documents the phrase “high performance HMI” by 2015. [Practitioner paper, p. 3](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/March%2031%202015%20-%20Operator%20Situation%20Awareness%20and%20Delivering%20ASM%20compliant%20High%20Performance%20HMIs%20Failure%20Modes%20and%20Success%20Factors.pdf#page=3)
- ISA maintains a public committee and standards listing for process-automation HMIs. The visual claims here come from credited displays and practitioners' descriptions of their own systems. [ISA-101 series listing](https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards)
- Yokogawa describes specific color roles in the CENTUM VP product family. Emerson explicitly distinguishes grayscale graphics from a wider high-performance design program and describes managed use of subdued data color. [Yokogawa technical report](#yokogawa-centum-vp-full-screen-and-window-modes) · [Emerson white paper, p. 11](https://www.emerson.com/is/content/emerson/en/corporate/shared-assets/documents/pws_008400-high-performance-control-room-operator-display-services.pdf#page=11)

## Dimension Synthesis

| Dimension | Observed relationship and scope | Confidence and variation |
|---|---|---|
| **Palette** | A generally quiet process field separates full-strength cues from smaller routine data accents. Compare Ashley Valley, the two Monterey generations, Castle & Key, ABB analog and Marathon CCR. | High for the examples. Moderate across the practice. Blue reads as data in the ABB/Ovation examples and as low alarm priority in the Marathon library. Castle & Key retains a teal field. |
| **Type** | Dark, compact numeric values are set apart from their grey tags in Marathon and in ABB's contrasting blue/green value roles. | Moderate for relative hierarchy, low for historical families, font features, exact sizes and viewing distance. |
| **Texture** | The thin route lines and embedded traces at Ashley Valley, Ovation and Döhler provide detail on otherwise subdued surfaces. | Moderate. The ABB Process Area retains shaded vessels. Flatness is a variable, with legible traces and boundaries the transferable relationship. |
| **Shape** | The HFES range indicator, Ashley Valley's adjacent triangles and Monterey's numbered priority shapes encode different kinds of position or state. | Moderate for these roles. Shape vocabularies vary by display and the photos cannot establish how operators learned them. |
| **Motion** | The public films contain successive edited views. The ABB and HFES comparisons establish two settled states in a printed reproduction. | Limited for software behavior. Update cadence, blinking semantics, interruption and historical reduced-motion support remain unknown. |
| **Spatial** | Marathon's named console groups and process screen have different levels of detail. Döhler retains contextual display area above an alarm list. Sasol documents linked detail. | Moderate for visible organization and source-described linking. Public materials give little evidence for cross-version navigation or small-screen reflow. |
| **Cultural markers** | Area tabs, trend panes, reference bands, instrument faceplates and priority columns are visible across the sampled operator and vendor views. | Moderate. The Marathon overview omits full process geometry, and the older NOVA display shares many motifs with a different visual hierarchy. |

## Image Descriptions

The [media ledger](high-performance-hmi/media-ledger.json) records the inspected reproductions, captions and exclusions. Page numbers locate PDF pages. Playback locations refer to the publisher's edited videos and are approximate. The full-page raster dimensions describe inspection scale rather than the source console's native pixel count. The visual descriptions estimate hues and relative contrast without colorimetric measurements.

## Direct Media Audit

The ledger contains 29 candidate views and context items. Twenty-seven were inspected at useful full-page, full-image or video-frame scale, including four additional versions in three duplicate groups. Two small publisher montages stayed thumbnail-only. The 14 qualifying works consist of 10 still exemplars and four case films, grouped by the underlying display project where a film shows several screens. Five qualifying works come from Honeywell's ASM archive, three from ABB, two from Emerson and four from Inductive Automation's case studies. Six of the stills are the lab display or manufacturer examples with field status unconfirmed. Other exclusions include older display comparators, sample icons, the design tool, a site photograph, and an integrator photograph with unconfirmed client context. Twenty temporary media downloads supported analysis. This record publishes links and original prose only. The paper rehearsal is a separate original application.

The first collection pass compared paired generations and the documented Honeywell/ASM projects. A second pass looked for independent color uses in the ABB, Emerson and Yokogawa libraries and disconfirmed the inherited implication that blue generally means selection and green means normal. A third pass looked outside the Honeywell and ABB console examples. The four integrator films added a teal field, a clear position cue, and additional cases where strongly colored routine structures and alarm indicators can be compared. Searching operator graphics, ASM-compliant displays, high-performance SCADA, and named upgrades returned product overviews, staged demonstrations and montage-scale slides more often than reusable, attributable, matched state recordings. Native graphics and field-state logs were unavailable through the public publisher materials inspected. The ten-work floor is met. The thirty-work target and matched routine/exception coverage remain open.

## Work and Claim Record (v1)

### NOVA Joffre human-centered interface

- **Work ID:** `nova-human-centered`. NOVA Chemicals, Honeywell Laboratories and Human Centered Solutions (deployment and research contributors). Applied in 2000, reported in 2005. Joffre, Alberta, Canada. Honeywell Total Plant System (TPS), human-centered console. Honeywell ASM archive.
- **Inspected view:** `nova-joffre-lineage` · Source text. 2005 paper, p. 1, introduction and first paragraph of Features. 2026-12-08. The authors date the AEGIS prototype to 1996 and describe the later Joffre implementation. [Paper, p. 1](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/case-studies/September%2028,%202008%20-%20Establishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit%20for%20a%20Human%20Centered%20Operator%20Interface%20An%20Industrial%20Evaluation.pdf#page=1)
- **Inspected view:** `nova-human-centered-p2` · Still. 1391 × 1800 PDF page. Fig. 1(A), upper screenshot pair. 2026-12-08. Pale working panes contain grey equipment, small magenta frames, and multiple colored traces below. At publication scale the color placement is visible while individual readings are soft. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/case-studies/September%2028,%202008%20-%20Establishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit%20for%20a%20Human%20Centered%20Operator%20Interface%20An%20Industrial%20Evaluation.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/case-studies/September%2028,%202008%20-%20Establishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit%20for%20a%20Human%20Centered%20Operator%20Interface%20An%20Industrial%20Evaluation.pdf#page=2)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### NOVA Joffre traditional interface

- **Work ID:** `nova-legacy`. NOVA Chemicals (operator), archived by Errington and co-authors. Older plant operating since 1984, display generation documented in 2005. Joffre, Alberta, Canada. Previous-generation Honeywell TPS workstations. Honeywell ASM archive.
- **Inspected view:** `nova-legacy-p2` · Still. 1391 × 1800 PDF page. Fig. 1(B), lower screenshot pair. 2026-12-08. Black fields carry repeated bright cyan, green and yellow blocks and linework across both displays. The paper describes use of several hues for different operating conditions. Specific state codes are too soft to read. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/case-studies/September%2028,%202008%20-%20Establishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit%20for%20a%20Human%20Centered%20Operator%20Interface%20An%20Industrial%20Evaluation.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/case-studies/September%2028,%202008%20-%20Establishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit%20for%20a%20Human%20Centered%20Operator%20Interface%20An%20Industrial%20Evaluation.pdf#page=2)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Sasol Synfuels Rectisol overview and linked detail

- **Work ID:** `sasol-experion`. Sasol Synfuels and Human Centered Solutions (project); Hardie Voges, Mischa Tolsma and Jamie Errington (presenters). 2009 platform changeover; 2011 conference account. Secunda, South Africa. Experion C300 operator display. Honeywell ASM archive.
- **Inspected view:** `sasol-experion-p17` · Still. 1800 × 1350 PDF page. left-hand schematic and lower-right trend within Display Coordination. 2026-12-08. Pale linked equipment uses grey lines, small magenta boxes around some diagram objects, colored tab markers and a separate blue/red trace pane. The large green blocks and purple arrow belong to the slide annotation. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/October%2031%202011%20-%20ASM%20Compliant%20HMI%20Graphics%20Design%20for%20Honeywell%20Experion%20at%20Sasol%20Synfuels.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/October%2031%202011%20-%20ASM%20Compliant%20HMI%20Graphics%20Design%20for%20Honeywell%20Experion%20at%20Sasol%20Synfuels.pdf#page=17)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Marathon Detroit CCR level 2 display

- **Work ID:** `marathon-ccr`. Marathon Petroleum Detroit Refinery, Human Centered Solutions and Honeywell (team); Jeff England and Dal Vernon Reising (presenters). 2013 conference reproduction. Detroit, Michigan, United States. Honeywell operator graphic, CCR level 2 creative layout. Honeywell ASM archive.
- **Inspected view:** `marathon-ccr-p18` · Still. 1800 × 1350 PDF page. Control Displays (Level 2), Creative Style. 2026-12-08. Pale pipe routes and grey equipment recede behind numeral capsules and position scales. Upper tabs hold blue circles and amber diamonds, and a pale amber tab marks the displayed area. Scattered purple M tags and green position dots occupy smaller regions. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf#page=18)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Marathon Detroit FCC level 1 overview

- **Work ID:** `marathon-fcc`. Marathon Petroleum Detroit Refinery, Human Centered Solutions and Honeywell (team); Jeff England and Dal Vernon Reising (presenters). 2013 conference reproduction. Detroit, Michigan, United States. Honeywell operator graphic, console-level KPI canvas. Honeywell ASM archive.
- **Inspected view:** `marathon-fcc-p23` · Still. 1800 × 1350 PDF page. Console Overview, KPI Selection. 2026-12-08. The FCC view groups dark numeric readings and short horizontal and vertical markers into named regions instead of drawing the pipe network. The purple letter marks are still visible among the grey groups. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf#page=23)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Functional overview display in the HFES comparison

- **Work ID:** `hfes-functional`. Anand Tharanathan, Jason Laberge, Peter Bullemer, Rich McLain and Dal Vernon Reising (Honeywell / Human Centered Solutions study team). 2010 presentation; screenshots dated 2009. Simulator study reported in San Francisco conference proceedings. Honeywell Station study display. Honeywell ASM archive.
- **Inspected view:** `hfes-functional-p5` · Still. 1800 × 1391 PDF page. right-hand Functional Overview Display. 2026-12-08. The study display groups labeled gauge shapes into equipment areas. The oversized pink outlines and names are slide overlays. Its paired range illustration shows a quiet in-band fill and a high-contrast out-of-band fill and outline. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf#page=5)
- **Inspected view:** `hfes-functional-state-pair` · Still. 1800 × 1391 PDF page. right column, Normal Variation and Abnormal Process Deviation diagrams. 2026-12-08. The authors isolate the same qualitative shape in two states. Grey fill stays inside the dashed reference area in the routine view. Black fill crosses the reference band and a bright magenta frame highlights the deviation. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf#page=8)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Schematic overview in the HFES comparison

- **Work ID:** `hfes-schematic`. Anand Tharanathan, Jason Laberge, Peter Bullemer, Rich McLain and Dal Vernon Reising (study team). 2010 presentation; screenshots dated 2009. Simulator study. Honeywell Station schematic comparison display. Honeywell ASM archive.
- **Inspected view:** `hfes-schematic-p5` · Still. 1800 × 1391 PDF page. left-hand Schematic Overview Display. 2026-12-08. Grey equipment silhouettes and pipe paths give context to numeric values in this matched study comparator. The pink grouping rectangles are annotations common to both displays. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/September%2030%202010%20-%20Functional%20Versus%20Schematic%20Overview%20Displays%20Impact%20on%20Operator%20Situation%20Awareness%20in%20Process%20Monitoring.pdf#page=5)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### ABB Process Area

- **Work ID:** `abb-process`. ABB (vendor and presenter). 2020 dated slide; capture date unconfirmed. Deployment unconfirmed. System 800xA high-performance graphic, product example. ABB Library.
- **Inspected view:** `abb-process-p16` · Still. 1800 × 1391 PDF page. Process Area chart at right. 2026-12-08. A bright red vessel fill and orange/yellow trend frames stand out against the grey process field, instruments and piping. Vessel and trend geometry repeat across the left and right halves. [Source](https://library.e.abb.com/public/73688a02b5124560be0bec44e7e31598/800xA%20ICSS.pdf) · [Media](https://library.e.abb.com/public/73688a02b5124560be0bec44e7e31598/800xA%20ICSS.pdf#page=16)
- **Handling:** ABB Library reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### ABB 800xA analog-input example

- **Work ID:** `abb-analog`. ABB (vendor and presenter). 2021 rev. C slide; HMI chrome shows 2014. Deployment unconfirmed. System 800xA high-performance faceplate example. ABB Library.
- **Inspected view:** `abb-analog-p27` · Still. 1800 × 1013 PDF page. two faceplates and accompanying color key. 2026-12-08. Blue readings and green editable values remain on both compact grey faceplates. The right plate adds orange and red parts to the scale and a numbered red polygon beside the header. [Source](https://library.e.abb.com/public/3ac762492bc04addb4ba7c41d1877ba3/3BSE093848_en_C_Heritage_System_Evolution_-%20SattLine%20DCS%20and%20of%20SattCon%20PLC_Ext.pdf) · [Media](https://library.e.abb.com/public/3ac762492bc04addb4ba7c41d1877ba3/3BSE093848_en_C_Heritage_System_Evolution_-%20SattLine%20DCS%20and%20of%20SattCon%20PLC_Ext.pdf#page=27)
- **Handling:** ABB Library reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### ABB D4 distillation graphic across two clients

- **Work ID:** `abb-d4`. ABB (vendor and publisher). 2026 operations client brochure. Deployment unconfirmed. System 800xA Operator Workplace and browser Operations Client, PG2 graphic. ABB Library.
- **Inspected view:** `abb-d4-p4` · Still. 1273 × 1800 PDF page. view 01, Operator Workplace with process graphic. 2026-12-08. The medium-grey backdrop carries low-area yellow and green pipe lines and slim colored trends. The neighboring chrome includes a separate high-contrast alarm area. Both client views preserve the same vessel and route geometry. [Source](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf) · [Media](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf#page=4)
- **Inspected view:** `abb-d4-browser` · Still. 1273 × 1800 PDF page. view 02, Operations Client with rendered graphic. 2026-12-08. The same yellow and green routes, vessel geometry and trace remain recognizable in the browser presentation. The header arrangement has changed. [Source](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf) · [Media](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf#page=4)
- **Inspected view:** `abb-d4-workspace` · Still. 1273 × 1800 PDF page. top, D4 graphic in top-right pane of four-pane workspace. 2026-12-08. The D4 inset repeats the geometry of views 01 and 02. A separate trend pane uses distinct colors for series and the alarm list shows warm fills with text and priority numerals. This reuses the D4 work. [Source](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf) · [Media](https://library.e.abb.com/public/f82d23807c9142e588191313327fcdc1/7PAA023920%20en%20A%20System%20800xA%20-%20Operations%20Client%E2%80%8B%20overview.pdf#page=4)
- **Handling:** ABB Library reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### ABB early 800xA operator workplace

- **Work ID:** `abb-heritage`. ABB (vendor/publisher). 2003 document version 031127. Deployment unconfirmed. IndustrialIT 800xA Process Portal. ABB Library.
- **Inspected view:** `abb-heritage-p5` · Still. 1350 × 1800 PDF page. upper operator-workplace image in the three-workplace composite. 2026-12-08. The teal field, shaded metal vessels and red and green indicators are visible. Overlapping maintenance and management screenshots conceal part of the operator view, and text is soft. [Source](https://library.e.abb.com/public/406372c3b8888040c1256f410033d319/AT_SystemsOperation.pdf) · [Media](https://library.e.abb.com/public/406372c3b8888040c1256f410033d319/AT_SystemsOperation.pdf#page=5)
- **Handling:** ABB Library reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Ovation WTP4 display

- **Work ID:** `ovation-water`. Emerson (vendor and publisher); site not identified in the case image. 2019 timestamp; PWS_008400 [5] white paper. Deployment unconfirmed. Emerson Ovation operator display example. Emerson archive.
- **Inspected view:** `ovation-water-p2` · Still. 1391 × 1800 PDF page. bottom screenshot, WTP4. 2026-12-08. Blue traces and readouts repeat inside and beside equipment on grey. Red and yellow are confined to selected status marks and outlined navigation segments, and the outlined tabs include symbols and counts. [Source](https://www.emerson.com/is/content/emerson/en/corporate/shared-assets/documents/pws_008400-high-performance-control-room-operator-display-services.pdf) · [Media](https://www.emerson.com/is/content/emerson/en/corporate/shared-assets/documents/pws_008400-high-performance-control-room-operator-display-services.pdf#page=2)
- **Handling:** Emerson archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Ovation Unit 1 overview

- **Work ID:** `ovation-hydro`. Emerson (vendor and publisher); site commissioning unconfirmed. 2020 screenshot; PWS_007998 [4] data sheet. Display labels identify the Tallulah Falls / Lake Rabun context. Emerson Ovation operator display example. Emerson archive.
- **Inspected view:** `ovation-hydro-p3` · Still. 1391 × 1800 PDF page. bottom screenshot, Unit 1 Overview. 2026-12-08. Blue traces, values and gauge ticks recur across muted sections. A few small yellow or magenta labels diverge from those data marks. A pale blue band runs behind some plots. The caption does not identify its meaning. [Source](https://www.emerson.com/is/content/emerson/de/corporate/shared-assets/documents/pws_007998-high-performance-control-room-services.pdf) · [Media](https://www.emerson.com/is/content/emerson/de/corporate/shared-assets/documents/pws_007998-high-performance-control-room-services.pdf#page=3)
- **Handling:** Emerson archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Yokogawa CENTUM VP full-screen and window modes

- **Work ID:** `yokogawa-centum`. Yokogawa (vendor); Tetsuya Kawashima (technical-report author). 2008 technical report. Japan, publishing context; deployment unconfirmed. CENTUM VP Human Interface Station on Windows Vista. Yokogawa Technical Reports.
- **Inspected view:** `yokogawa-centum-p3` · Still. 1272 × 1800 PDF page. Fig. 3 full-screen left and window mode right. 2026-12-08. The vendor example retains saturated equipment symbols on both pale and dark diagram fields. These are two workspace modes and the small printed reproduction supports only large-scale comparison. [Source](https://web-material3.yokogawa.com/rd-tr-r00045-010.pdf) · [Media](https://web-material3.yokogawa.com/rd-tr-r00045-010.pdf#page=3)
- **Handling:** Yokogawa Technical Reports reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Ovintiv webinar contact sheet

- **Work ID:** `ovintiv-overview`. CSE ICON (integrator and slide credit). May 2025 webinar. Site unlisted in slide. Ignition upstream dashboard, overview and detail montage. Inductive Automation webinar.
- **Inspected view:** `ovintiv-overview-p14` · Still. 1800 × 1013 PDF page. six display thumbnails in the solutions comparison. Thumbnail-only. 2026-12-08. Light and dark treatments and the level headings are visible, but the source thumbnails do not allow item-level verification of state encoding. [Source](https://assets.inductiveautomation.com/s3fs-production/2025-05/May%202025%20Webinar%20Slides%20DL.pdf?VersionId=PAgTUPkC0ZH8dXT146NdGfS1qBh1Ga7o) · [Media](https://assets.inductiveautomation.com/s3fs-production/2025-05/May%202025%20Webinar%20Slides%20DL.pdf?VersionId=PAgTUPkC0ZH8dXT146NdGfS1qBh1Ga7o#page=14)
- **Handling:** Inductive Automation webinar reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### DeltaV Live layout configuration example

- **Work ID:** `emerson-config`. Emerson (vendor and author). September 2025 white paper. Product example; no plant named. DeltaV Live Engineering design tool. Emerson archive.
- **Inspected view:** `emerson-config-p18` · Still. 1391 × 1800 PDF page. layout authoring UI. 2026-12-08. The engineering layout editor shows frame and toolbar arrangement. It is evidence of the design tool, and does not supply an operator display state for this comparison. [Source](https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/welcome-to-deltav-live.pdf) · [Media](https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/welcome-to-deltav-live.pdf#page=18)
- **Handling:** Emerson archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Marathon Detroit icon library specimens

- **Work ID:** `marathon-library`. Marathon/Human Centered Solutions/Honeywell project team; England and Reising (presenters). 2013 conference reproduction. Detroit, Michigan, United States. Operator-interface icon specimens in slide. Honeywell ASM archive.
- **Inspected view:** `marathon-library-p10` · Still. 1800 × 1350 PDF page. Alarm Icon Presentation specimens. 2026-12-08. The slide legend assigns a square, diamond and circle to different priority marks. Their corresponding colors are red, amber and blue; the blue circle appears again on the full CCR display tabs. [Source](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf) · [Media](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/presentations/June%2019%202013%20-%20Successes%20and%20Challenges%20for%20Designing%20Effective%20L1%20and%20L2%20Displays.pdf#page=10)
- **Handling:** Honeywell ASM archive reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Castle & Key distillery displays

- **Work ID:** `castle-key`. Gray AES (integrator), Castle & Key operators (design contributors). Ignition migration case study, 2025 publication assets; exact commissioning date unverified. Frankfort, Kentucky, United States. Ignition operator display. Inductive Automation case film.
- **Inspected view:** `castle-key-video` · Playable. 1920 × 1080 publisher rendition, inspected at full frame and in chronological frame sequence. Gin Still tablet at 02:06 and 32-inch Still at 03:52. 02:04–02:09 and 03:48–03:54, filmed tablet and laptop. 2026-12-08. Teal spans both scenes behind grey equipment and pipe paths. A stronger dark-blue tag and cyan control coexist with red or orange-red local items in the laptop overview. The integrator says operators asked to retain the background color. [Source](https://links.inductiveautomation.com/resources/casestudy/castle-and-key) · [Media](https://fast.wistia.net/embed/iframe/0lt7cfa4va)
- **Handling:** Inductive Automation case film reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Ashley Valley oxidation ditch display

- **Work ID:** `ashley-valley`. APCO Inc. (integrator) and Ashley Valley Water Reclamation Facility (operator). 2020 display capture; 2021 project-gallery asset. Vernal area, Utah, United States. Ignition Perspective operator display, APCO upgrade. Inductive Automation case film.
- **Inspected view:** `ashley-valley-video` · Playable. 1920 × 1080 publisher rendition, inspected at full frame and in chronological frame sequence. wide oxidation ditch at 01:27. 01:25–01:30 and 04:30–04:35, filmed console and close-up. 2026-12-08. Two red vertical fills stand out among grey and pale-blue neighboring scales with small triangular markers. The branch layout uses thin subdued lines. A quiet top-of-page alarm table remains visually distinct from the red gauges. [Source](https://inductiveautomation.com/resources/customerproject/perspective-exceeds-expectations-for-water-facility) · [Media](https://fast.wistia.net/embed/iframe/tmgbdvy4q8)
- **Inspected view:** `ashley-valley-gauge-detail` · Still. 1920 × 1080 publisher rendition, inspected at full frame and in chronological frame sequence. 04:32 crop of the same oxidation ditch screen in the filmed close-up. 2026-12-08. The triangular marker at the bottom of the red gauge differs from a neighboring marker aligned within its pale band. A small trace and dashed limits share that gauge's local region. [Source](https://inductiveautomation.com/resources/customerproject/perspective-exceeds-expectations-for-water-facility) · [Media](https://fast.wistia.net/embed/iframe/tmgbdvy4q8)
- **Handling:** Inductive Automation case film reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### California American Water Monterey redesign

- **Work ID:** `monterey-new`. Flexware Innovation (integrator) and California American Water (operator). Late-2023 screen capture period; vendor case study. Monterey area, California, United States. Ignition operator HMI, redesigned operator display. Inductive Automation case film.
- **Inspected view:** `monterey-new-video` · Playable. 1920 × 1080 publisher rendition, inspected at full frame and in chronological frame sequence. redesigned Toro display at 04:28. 04:26–04:34, filmed redesigned display and detail overlay. 2026-12-08. Pale grey equipment and tables carry light-blue level fills and small embedded traces, while the top alarm dock uses numbered shapes in warmer or brighter hues. The details retain labels and small readouts. [Source](https://inductiveautomation.com/resources/casestudy/water-utility-implements-ignition-system-to-improve-efficiency-compliance-and-reporting) · [Media](https://fast.wistia.net/embed/iframe/263shtsa2y)
- **Handling:** Inductive Automation case film reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Döhler Paarl supervisory displays

- **Work ID:** `dohler-paarl`. INTEG System Integrators (integrator) and Döhler South Africa (operator). 2025 interface footage. Paarl, South Africa. Ignition Perspective SCADA operator screens. Inductive Automation case film.
- **Inspected view:** `dohler-paarl-video` · Playable. 1920 × 1080 publisher rendition, inspected at full frame and in chronological frame sequence. bulk storage at 04:48 and alarm panel at 09:06. 04:46–04:51 and 09:04–09:17, direct screen capture. 2026-12-08. In bulk storage, one red-framed card stands out among grey cards with smaller green and amber marks. The Emulsion Production overview stays visible behind a panel with priority labels. Red fills Critical rows while a Diagnostic-only view shows light rows. [Source](https://inductiveautomation.com/resources/casestudy/dohler) · [Media](https://fast.wistia.net/embed/iframe/q0cyqaoxlt)
- **Handling:** Inductive Automation case film reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### California American Water legacy Toro display

- **Work ID:** `monterey-legacy`. California American Water (operator); interface designer unconfirmed. 2023 on-screen timestamp; old interface shown in migration case film. Monterey area, California, United States. Pre-migration Monterey operator graphics. Inductive Automation case film.
- **Inspected view:** `monterey-legacy-still` · Still. 1920 × 1080 publisher video frame. 00:47 frame, previous Toro Treatment Plant interface. 2026-12-08. A cyan field carries glossy red and green equipment graphics, several green ready/in-service marks and blue tank fills. The repeated red and green equipment compete visually with the cyan field. [Source](https://inductiveautomation.com/resources/casestudy/water-utility-implements-ignition-system-to-improve-efficiency-compliance-and-reporting) · [Media](https://fast.wistia.net/embed/iframe/263shtsa2y)
- **Handling:** Inductive Automation case film reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### SEID compressor package display

- **Work ID:** `seid-package`. SEID (integrator/publisher); client and photographer uncredited. 2026 article. Italian publishing context; deployment unconfirmed. Photograph of a compressor-package screen. SEID technical article.
- **Inspected view:** `seid-package-photo` · Still. 1920 × 1280 publisher image. article lead photograph, middle cooling-water loop. 2026-12-08. Bright blue, yellow and green route strokes cover a large share of the grey diagram. Yellow also fills certain local readings. The producer’s design article illustrates it without confirming its project or which selection state was photographed. [Source](https://www.seid.it/insights/articles/high-performance-hmi-isa-101-guide/) · [Media](https://www.seid.it/wp-content/uploads/2026/11/007-hmi-process-graphic-compressor-package-seid.webp)
- **Handling:** SEID technical article reproduction. Individual reproduction credit and rights unconfirmed, reviewed 2026-12-08. Link and analyze only.

### Claims

| ID and basis | Claim, source and scope | Confidence and limit |
|---|---|---|
| `nova-history` · Documented | Errington and colleagues describe the 1996 AEGIS prototype and the NOVA adaptation at Joffre in 2000 in `nova-joffre-lineage`. | High for that project's documented lineage. Term coinage and later revivals are unestablished. |
| `comparative-hierarchy` · Observed | The lower Joffre view `nova-legacy-p2` repeats bright cyan and yellow across wide black fields. Its neighboring human-centered view `nova-human-centered-p2` and the two filmed Monterey views `monterey-legacy-still` and `monterey-new-video` show different distributions of contrast across routine and highlighted elements. | High for the visible area and relationships. Display size, capture and implementation differences prevent isolating a palette effect. |
| `hue-roles` · Documented | Marathon's legend at `marathon-library-p10` assigns blue circles to a lower alarm priority. ABB's key at `abb-analog-p27` assigns dark blue to process values and green to editable values. | High for attributed meanings in these examples. The assignments vary between the two projects. |
| `data-color` · Observed | Blue readouts, traces and gauge ticks repeat across several units in `ovation-hydro-p3`, while magenta or yellow marks are localized on tabs and beside a small number of readings. | High for the illustrated placement. The publication does not identify every colored state or its activation behavior. |
| `range-example` · Observed | The lab illustration in `hfes-functional-state-pair` puts the fill inside the dashed range for its normal example. Its lower shape crosses the band and gains a magenta outline. In the installed Ashley Valley view `ashley-valley-gauge-detail`, a triangle also gives position, beside the red or pale bands. | High for the depicted relationship. Slide artwork, camera framing and event state limit inference about actual operating behavior. |
| `teal-exception` · Observed | In `castle-key-video` the non-gray base covers the field while red-orange tags sit close to the values and gray equipment stays visually subordinate. In `abb-d4-browser` subdued colored pipe strokes persist beneath separate display chrome. | Moderate for relative salience. Castle & Key's case article attributes the teal base to operator preference. The exact hue is camera-dependent. |
| `separation` · Observed | The tailored assembly of repeated readings in `marathon-fcc-p23` differs from the equipment routing in `marathon-ccr-p18`. In `dohler-paarl-video`, the priority wording and contrasting rows occupy an alarm pane separate from the supervisory diagram. | High for the visible arrangement. The captures do not establish a universal hierarchy or interaction. |
| `wayfinding` · Documented | The Sasol authors describe how linked views present additional detail for the selected item in `sasol-experion-p17`. | Moderate. The slide includes an annotated snapshot and text, leaving timing and interruption unknown. |
| `relationship` · Inferred | Color works in these displays as one part of an attention hierarchy. Position and nearby reference context help explain why an item stands out, as suggested by `ashley-valley-gauge-detail`, `hfes-functional-state-pair` and `dohler-paarl-video`. | Moderate. The displays and figures support a design interpretation. The sample does not isolate causes of operator performance. |
| `paper-rehearsal` · Proposed | In the [original paper rehearsal](../../docs/examples/paper-rehearsal/README.md), use a stable three-row comparison with a shared scale, a written exception and a direct link to current count, expected range and trend. Use instantaneous state replacement. | The test reads Assembly's 26 sheets against 12–20 and Rising at 320 px with color and graphic information suppressed. The task covers fictional inventory only. |

## Analysis

Ashley Valley is the handoff reference. Start with the wide frame at 01:27 for the relative quiet of the diagram and then inspect 04:32 for the exact relationship between the triangle, band, label and adjacent trend. Castle & Key is the clearest departure from the gray field, retaining teal with localized higher-salience signals. A nearby counterexample is the legacy Monterey view. It uses blue across both structure and background and repeats saturated equipment and ready markers. The [original paper rehearsal](../../docs/examples/paper-rehearsal/README.md) tests the visual relationship without using factory equipment symbols, network connectivity or real operating data.

## Connections

- [Flat Design](../../skills/aesthetic-literacy/aesthetics/flat-design.md) can share plain rectangular components. On the paper-inventory brief, repeat the complete reading and range in each row and make the exception directly locatable. Those relationships can survive a different theme or reflow.
- [Material Design](../../skills/aesthetic-literacy/aesthetics/material-design.md) shares grouping and readable component roles. [J-Gov Futurism](../../skills/aesthetic-literacy/aesthetics/j-gov-futurism.md) shares restrained institutional data. [Brutalism](../../skills/aesthetic-literacy/aesthetics/brutalism.md) shares clear structure. The operator-display evidence ties that structure to comparative monitoring.

## Research Updates

- 2026-12-08: Supersedes the brief-only guidance below with a reviewed 14-work sample and version 1 work-and-claim record. The earlier blue-selection and green-normal mappings now read as possible local roles. Short linear updates, scrolling and escalation animations lack corroborating historical timing evidence. The worked demonstration uses written state, geometry and instant replacement. See the [reviewed disposition](high-performance-hmi/research-disposition.json).

## Historical profile — 2026-06-16 to 2026-11-30

The original brief-only profile follows for comparison. Its account of zero reviewed works applies to that earlier record.

> **Origin**: Standards-backed industrial operator-interface philosophy translated into frontend dashboard practice. The core visual thesis is exception-first cognition: quiet grayscale overview, clear process structure, and color reserved for abnormal or action-bearing state.

### Source / Evidence Links

- https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards
- https://corsosystems.com/posts/the-high-performance-hmi-handbook-and-you-part-1


### Dimension Synthesis

The table brings together source context and proposed design treatments. The profile supplies no measured trait frequencies.

| Dimension | Design interpretation | Supporting details | Variations and limits |
|---|---|---|---|
| **Palette** | grayscale operating base; red/amber accents reserved for alarms/exceptions | muted blue selected states; green confirmed normal state | dark sub-panels for specialized traces only |
| **Type** | neutral sans with tabular numerals; compact labels; heavy live values | monospace tag IDs and process codes | condensed industrial grotesk for dense modules |
| **Texture** | flat matte panels, ruled grids, trend traces | diagram strokes and status lamps | simulated hardware frames, used sparingly |
| **Shape** | rectilinear panels, process blocks, alarm rails | orthogonal pipe diagrams and compact controls | slight radius on noncritical chips |
| **Motion** | state-driven updates, trend scroll, alarm escalation | short linear value transitions | no decorative motion |
| **Spatial** | overview-first dense dashboard; persistent alarm/status zones | split overview/detail layouts | mobile crops that reduce density but keep exception hierarchy |
| **Cultural markers** | tank/pipe diagrams, KPI tiles, alarm priority tables, trends | operator logs and maintenance chips | SCADA nostalgia only if clearly subordinated to modern readability |


### Image Descriptions

No image corpus was collected for this limited-evidence profile (`image_count: 0`). The dimensional synthesis above is grounded in the cited source links and the implementation brief rather than reviewed image evidence; future canonical migration should not treat this profile as having source-backed visual corpus descriptions until images are collected.


### Analysis

_Analyzed: 2026-06-16 | Images reviewed: 0 | Analyst: implementation brief synthesis_

High-performance HMI translates industrial operator doctrine into web UI. ISA-101 frames HMI as a standards-backed discipline for process visualization; Corso Systems' HMI Handbook discussion emphasizes high-performance graphics as a cognitive/situational-awareness practice rather than decorative dashboard styling.

#### Color

The palette must remain quiet until state changes require attention. Red, amber, and orange are not brand accents; they are operational signals.

#### Typography

Tabular numerals and compact labels matter because operators compare live values, setpoints, and trend histories under time pressure.

#### Texture

Texture comes from data primitives: process pipes, trend grids, ruled tables, and status lamps. Faux industrial texture weakens the professional signal.

#### Motion

Motion is low-dependency and should communicate live state, process flow, or alarm escalation. Decorative animation is off-model.

#### Layout

The layout should start with an overview and support drill-down. Persistent alarm and status zones are more important than hero imagery.


### Connections

- **`material-design` / `flat-design`** — shares clarity and flatness, but HMI is exception-driven and industrial, not consumer-friendly.
- **`j-gov-futurism`** — shares dense institutional data, but HMI is real operational doctrine rather than fictional bureaucracy.
- **`brutalism`** — shares hardness, but HMI's harshness serves cognition and safety, not expression.


### Research Updates

*2026-06-16 — Initial knowledge profile created from `.hermes/research/new-aesthetic-candidates/final-selection-implementation-brief.md`; promoted into the dictionary in the same change set, so `new_aesthetic: false`.*
