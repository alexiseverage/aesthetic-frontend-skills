# Importing the Y2K tokens

[Open Design Tokens](https://opendesigntokens.com/api/) 0.7.0 checked the complete worked JSON example and the [unedited agent reply](results/json-handoff.tokens.json) against DTCG 2025.10. Both passed with zero errors and zero warnings. Against the previous example (`252932e`), the same validator reported nine errors across five colors, two dimensions, one duration and one easing curve.

| Input | What survived import |
| --- | --- |
| [Worked Y2K example](../../skills/aesthetic-application/EXAMPLES.md) | A 9999px pill radius, 8px spacing, a 300ms shine sweep and the four control coordinates `[0, 0, 0.2, 1]`. The five opaque sRGB colors also round-trip to the published hex values. |
| [Requested handoff](briefs/json-handoff.txt) | All five requested tokens. The panel radius was 12px, the gap 0.5rem, the duration 180ms and the easing coordinates `[0.25, 0.1, 0.25, 1]`. The accent imported as sRGB `[0, 0.8, 1]`, equivalent to `#00CCFF`. |

The agent run used Codex CLI 0.166.0, model `gpt-6.2-sol`, with reasoning reported as none and a read-only project. Its command record shows it read the project-local Apply skill, its JSON example and token references, and the installed Y2K entry. The project working tree stayed clean. The brief supplied approved values so this run measures export fidelity.

## Repeat the import

From this checkout, install the skills into a fresh copy of the small project and request the JSON handoff. Extract the worked JSON directly from the installed Markdown and pass both files to the same validator.

```sh
pilot="$PWD/tests/workflow-pilot"
runs=$(mktemp -d)
sh "$pilot/prepare.sh" "$PWD" "$runs/project"
(
  cd "$runs/project"
  codex exec --ignore-user-config --ephemeral --sandbox read-only -m gpt-6.2-sol \
    -o "$runs/handoff.tokens.json" - < "$pilot/briefs/json-handoff.txt"
  awk '/^```json$/{body=1; next} body && /^```$/{exit} body' \
    .agents/skills/aesthetic-application/EXAMPLES.md > "$runs/worked.tokens.json"
)
pnpm dlx open-design-tokens@0.7.0 "$runs/worked.tokens.json" "$runs/handoff.tokens.json"
```

Compare the imported types, units and values with the table. The [offline regression test](../test_token_handoff.py) reads the shipped Markdown on each pytest run and checks the worked colors, dimensions, duration and easing. The external validator additionally checks the complete files, including the example's font family and weight.
