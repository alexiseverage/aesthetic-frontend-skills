# Reading a flame graph without color (#360)

**Keep the existing [CPU Flame Graphs](../../../../skills/aesthetic-literacy/aesthetics/cpu-flame-graphs.md) guidance.** Both released handoffs already let the reader identify the widest branch, check the sampling unit and denominators after zoom, and count nested hits once. The [proposed exercise](candidate-passage.txt) made some instructions more explicit but changed neither decision. Neither brief exposed a failing reading to repair.

| New brief | Released handoff | Candidate handoff | Independent check |
| --- | --- | --- | --- |
| [320px dispatch phone](dispatch.txt) | [Underlined hits and a persistent readout](dispatch-base.txt) | [Hatched hits and a readout below the graph](dispatch-candidate.txt) | Both picked `send` at 360/600 CPU stack samples. The 90 in `send_packet` already count toward those 360. The child fills 25% of the zoomed branch and 15% of the capture. |
| [Build workstation docked at 300px](build.txt) | [Pinned names and values](build-base.txt) | [Full name and both fractions below the plot](build-candidate.txt) | Both picked `compile` at 480/800 samples. Three hits cover 80 + 240 = 320 samples. The 40 in `emit_tag` fall inside `emit_ir`, which takes 50% of the branch and 30% of the capture. |

All four used upward nesting for call depth and inclusive width for cost. Grouping by call path loses event order, so neither the position of `poll` nor the width of `compile` proves which ran first. Both phone replies proposed timestamped signals to answer that question. Both workstation replies used [Logic Waveform Viewers](../../../../skills/aesthetic-literacy/aesthetics/logic-waveform-viewers.md) for the separate recording. Stepping the shared cursor from 3 to 6 ms raises the displayed `write` value while `ready` stays high. The traces stay put.

Each proposal included search, arrow navigation, Enter to zoom, Escape to restore and visible keyboard focus. The candidate made the phone reset proportions explicit and described moving up to a child on the workstation. The released handoffs already gave both fractions and a way back. The proposed marks and readout placements can vary without changing the answer.

The [Linux tar observation](../../../../knowledge/aesthetics/cpu-flame-graphs.md#image-descriptions) concerns the arrangement of calls. The candidate's export numbers and interactions were a design exercise. All four replies labeled the captures fictional and none claimed historical behavior or a verified render. This was one prompted handoff per installation per brief. Actual keyboard operation, fit and reader performance remain untested.

## Repeat or withdraw

Start both exports at [the reviewed release](https://github.com/alexiseverage/aesthetic-frontend-skills/tree/7dc483829105af89edf7b8d75594d5fafbb7439c). Exclude the [permanent exemptions](../../../../scripts/validation_common.py) before copying entries, filter their rows from the temporary index and manifest and update the full counts. In the candidate export replace only the body of Frontend / UI Guidance in CPU Flame Graphs with the linked passage. Leave both research links as released for this offline comparison.

Use [prepare.sh](../../prepare.sh) for each fresh listening room project. Pass the corresponding brief unchanged on stdin to `codex exec --ignore-user-config --ephemeral --sandbox read-only -o OUTSIDE_REPLY -` from the project. The four runs on 2026-12-29 used CLI 0.166.0 and gpt-6.3-astra with reasoning effort none. Logs confirmed reads of local Apply, the output contract, Literacy index and both entries. No research reads occurred. Each installation matched its export afterward and all four working trees stayed clean. Saved answers normalize the final newline.

Revert the #360 commit to withdraw the trial record. No distributed file changes with this decision.
