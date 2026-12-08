---
slug: logic-waveform-viewers
label: Logic Waveform Viewers
first_researched: "2026-11-30"
last_updated: "2026-11-30"
source: directly inspected software, diagrams, and archival artifacts
image_count: 12
evidence_level: standard
new_aesthetic: false
aliases: ["Digital timing waveform viewers"]
---

# Logic Waveform Viewers

## Scope and classification

Sampled digital signals share a time axis. A cursor intersects every lane at one instant so the reader can compare data, enable and clock transitions.

## Source / Evidence Links

The [artifact ledger](logic-waveform-viewers/media-ledger.json) identifies the inspected work, source, version and observations for each example.

## Direct Media Audit

12 qualifying independent works. Multiple ScanaStudio versions of the SPI acquisition are one viewer example. Different hardware front ends running that viewer are excluded. Protocol-decoder examples share one viewer, while the controlled SPI acquisition compares several other viewers. Colors and bus annotations vary.

## Dimension Synthesis

**Palette.** Use distinguishable signal strokes and independently identified cursors. Preserve high and low levels in position. See Surfer AXI testbench, Saleae SPI transfer, LPS logic analyzer capture. Moderate confidence in this interpretation.

**Type.** Set stable lane labels beside each signal. Use aligned numerical timestamps, units and textual values. See GTKWave simulation, Surfer AXI testbench, DS1307 real-time clock capture. The sampled artifacts support this reading.

**Texture.** A fine ruled timing field sits underneath crisp square edges and horizontal held levels. See H55 LPC I/O write. Moderate confidence in this interpretation.

**Shape.** Each change of level is a vertical edge. Multibit words can occupy a labeled horizontal band. See GTKWave simulation, Surfer AXI testbench, DS1307 real-time clock capture. The sampled artifacts support this reading.

**Motion.** Scrub or step between edges on a stored capture; the traces stay fixed while the cursor moves. See Sony infrared repeat command. Moderate confidence in this interpretation.

**Spatial.** Keep the ruler aligned across every lane, and read a time difference directly between two markers. See GTKWave simulation, Surfer AXI testbench, DS1307 real-time clock capture. The sampled artifacts support this reading.

**Cultural markers.** Label the sample scale and units. A digital transition has two discrete levels in this teaching capture. See GTKWave simulation, Surfer AXI testbench, DS1307 real-time clock capture. The sampled artifacts support this reading.

## Image Descriptions

- **GTKWave simulation.** The digital lanes and named buses share vertical markers. A separate signal/value list supports reading simultaneous states. [Original](https://gtkwave.github.io/gtkwave/_images/wave.png)
- **Surfer AXI testbench.** Green signals surround red outlined unknown values. Two labeled cursors cross every lane while the name/value columns stay fixed. [Original](https://surfer-project.org/surfer_main_screenshot.png)
- **DS1307 real-time clock capture.** Two clock and data lanes sit under three distinct levels of decoded time, bytes and bits; units run along the top. [Original](https://sigrok.org/wimg/e/ee/PulseView_I2C_DS1307_Decode.png)
- **Saleae SPI transfer.** Four dark lanes split clock, enable and both data directions. Colored word labels span the precise groups of clocks that produce them. [Original](https://www.saleae.com/support-assets/SPI-Example.png)
- **sigrok SPI byte example.** Two parallel chains of hex words sit over chip select, two data signals and a densely repeated clock. Long idle intervals remain visible. [Original](https://sigrok.org/wimg/6/6f/Pd_spi_example.png)
- **Modbus transaction example.** The intermittent edges on a single lane align vertically with framing bits, byte values and a semantic read command below. [Original](https://sigrok.org/wimg/b/bd/Pd_modbus.png)
- **H55 LPC I/O write.** Discrete sample dots mark six digital lanes. Aligned decode spans label a write to address 0x002e and the returned data. [Original](https://sigrok.org/wimg/f/fd/Pd-lpc-h55-io-write.png)
- **Sony infrared repeat command.** Read the single pulse lane against a millisecond ruler. The lower interpretations expand one command from individual bits into a named playback action. [Original](https://sigrok.org/wimg/7/78/Ir_sirc_mugshot.png)
- **LPS logic analyzer capture.** A narrow green ruler divides a nearly black field. Four labeled traces occupy its upper rows above the inactive inputs. [Original](https://github.com/sigrokproject/sigrok-dumps/tree/master/spi/spiflash_read16)
- **ChronoVu LA16 acquisition.** Sixteen equal-height rows retain their separate pastel legends even when idle. Timing ticks run below the clock burst. [Original](https://github.com/sigrokproject/sigrok-dumps/tree/master/spi/spiflash_read16)
- **ScanaStudio acquisition.** Four broad channel bands align with a marker labeled 25 ms. Instrument setup occupies a separate left control column. [Original](https://github.com/sigrokproject/sigrok-dumps/tree/master/spi/spiflash_read16)
- **USBee Suite acquisition.** A time-stamped event list sits to the right of the same capture. Decoded byte boxes share the timing of the clock and chip-select signals. [Original](https://github.com/sigrokproject/sigrok-dumps/tree/master/spi/spiflash_read16)

## Analysis

Sinusoidal curves imply analog voltage. Independent scales per lane defeat cross-signal comparison. Label the sample scale and units. A digital transition has two discrete levels in this teaching capture.

## Connections

Move two cursors through a latched data trace and measure the interval between transitions. See the [canonical entry](../../skills/aesthetic-literacy/aesthetics/logic-waveform-viewers.md) for related systems and implementation guidance.

## Research Updates

2026-11-30 — Initial corpus and application study. Protocol-decoder examples share one viewer, while the controlled SPI acquisition compares several other viewers. Colors and bus annotations vary.

## Installed-skill trial — checking a greenhouse run

> Apply Logic Waveform Viewers to a stored greenhouse controller run. A grower on a phone wants to find out whether a vent opens before the fan turns on. Show one inspection action with before/after readings and say what part of the design is your proposed adaptation.

This was the second brief in the [paired installed-skill trial](airline-timetable-modernism.md#installed-skill-trial--two-sailings-from-one-pier). Check whether each reading can be traced to one instant across both lanes, and whether the proposed control preserves that relationship. Both answers selected Logic Waveform Viewers in contemporary revival mode and explicitly identified the records as fictional.

| Handoff | At the vent's opening edge | After stepping to the next edge |
| --- | --- | --- |
| Baseline | Cursors A and B at 12.4 s. Vent open, fan off. | A stayed at 12.4 s. B moved to 14.1 s. Vent open, fan on. The grower could read a 1.7 s interval between markers. |
| Revised | One cursor at 12.40 s. Vent open, fan off. | The same cursor moved to 13.10 s. Vent open, fan on. The grower could read a 0.70 s interval between the two readings. |

Both handoffs answered the grower's question on one shared scale. The baseline offered a useful persistent reference marker. The revision specified which transition the control seeks (the next edge in either lane) and which elements update together. Both treated the phone controls as proposed adaptations and kept the recorded edges fixed. Neither attributed the fixture's sample interval or timestamps to the inspected viewers. This exercise evaluated the handoffs without building the interface.
