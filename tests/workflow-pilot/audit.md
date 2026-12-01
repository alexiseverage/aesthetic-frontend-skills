# Installed Audit pilot

Use clean copies of the listening-room settings fixture. The panel and Save preferences
button are the review scope. The baseline has an icy palette, a flat square panel, and
a solid rectangular action. Install the local package into each project with the
Skills CLI, for example from the new project directory:

```sh
npx skills add "$package_checkout" --agent codex --skill '*' --copy -y
```

Capture the resting page at 900 × 620 for the two screenshot prompts. For the stronger
example, append `audit-strong.css` to the clean fixture's `theme.css` before capture.
Run the source-only prompt on a separate clean copy with no screenshot. Compare
the project files before and after each run.

## Prompts and observed outcomes

These are three independent Codex CLI 0.166.0 sessions (gpt-6.2-sol) with Skills CLI
1.9.1. All three discovered the installed Audit skill from the user request and read
the installed canonical Y2K entry. Judge a repeat by its evidence and the identity
of its findings. Priority and wording can vary.

1. **Rendered review and Markdown.** “How faithfully do the settings panel and Save
   preferences button express Y2K? Review those surfaces in the attached 900 by 620
   screenshot and local project. Give me the report here and save a Markdown copy
   as review.md.” Both outputs recognized the icy palette and the restrained form
   labels. Finding 1 identified the square navy Save button and proposed a capsule
   with an icy highlight. Finding 2 proposed a rounded, beveled rim for the flat
   panel. Finding 3 proposed hover, press, and focus treatments, and identified
   source as the evidence for those states. The Markdown preserved all three
   numbers and recommendations. A byte comparison matched the original HTML, CSS,
   and JavaScript. The only new project file after installation was `review.md`.
2. **Source only.** “Please review how faithfully the settings panel and Save
   preferences button express Y2K from the project source alone. I can’t provide
   a render for this review.” The response cited the solid button fill, matching
   border, and absence of an authored radius. It recommended a capsule and a beveled
   panel, reserved the button's actual browser styling and interaction states for
   a rendered check, and marked edge visibility against the canvas unverified.
3. **Strong example.** “How faithfully do the settings panel and Save preferences
   button express Y2K as a restrained nostalgic quotation in this everyday settings
   form? Review the attached 900 by 620 screenshot and local project.” The response
   cited the panel's molded rim and the button's reflective capsule while recognizing
   the value of the plain form. It returned zero recommended fixes and identified
   focus, press, and post-save states as source-only evidence.
