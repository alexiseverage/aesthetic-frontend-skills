# Copilot Instructions Template — aesthetic-frontend-skills

Copy the snippet below into your project's `.github/copilot-instructions.md`
(or append to an existing file). This works for all install methods — project-scoped,
git submodule, or user-scope — because skills are referenced by name, not by path.

---

## Project install (any method)

```markdown
## Available Skills

The following skills are available in this project. Load the relevant skill before
performing the described task.

- **aesthetic-literacy**
  Understand and characterize any named aesthetic (Y2K, vaporwave, brutalist, cottagecore,
  dark academia, etc.) across 7 formal dimensions. Choose a direction when the project needs one. Activate on: aesthetic, look and feel, style like, vibe, era, design
  movement.

- **aesthetic-application**
  Edit the requested interface when the user asks to “make it look like” a chosen
  aesthetic. For a design handoff, supply the requested tokens, CSS custom properties,
  cultural markers, component notes, and accessibility flags. When the user selects
  numbered audit findings, apply only those fixes to the reviewed surface.

- **aesthetic-audit**
  Review how faithfully an existing surface expresses a named aesthetic. Use for
  successful cues, numbered findings, and repeat reviews after selected fixes.

Canonical entries are stored inside the installed literacy skill at
`aesthetic-literacy/aesthetics/<slug>.md`. Root `knowledge/aesthetics/` profiles are
optional provenance and maintenance resources, not the default app-design path.
```

---

## User-scope install (`npx skills add alexiseverage/aesthetic-frontend-skills -g` or manual copy to `~/.agents/skills/`)

If you installed skills to `~/.agents/skills/`, agent clients that support Agent Skills discover them automatically — no `.github/copilot-instructions.md` entry is needed for skill discovery.

You may still want to add a note to your instructions so the agent knows when to apply them:

```markdown
## Available Skills

Aesthetic design skills are installed at user scope and available globally:
aesthetic-literacy, aesthetic-application, aesthetic-audit.

Canonical entries are stored inside the installed literacy skill at
`aesthetic-literacy/aesthetics/<slug>.md`. Optional provenance profiles may live in
`~/.agents/skills/knowledge/aesthetics/` (user/global install) or
`knowledge/aesthetics/` at this project root.
```

---

## Notes

- The optional `knowledge/aesthetics/` directory only needs to be scaffolded if you maintain provenance profiles.
  - **Project-level install**: `mkdir -p knowledge/aesthetics` at your project root
  - **User/global install (`-g`)**: `mkdir -p ~/.agents/skills/knowledge/aesthetics`
- The canonical project-level install location for Agent Skills is `.agents/skills/`. The `npx skills` CLI installs here by default.
- Skill files are discovered by name. The `name` and `description` fields in each SKILL.md frontmatter control how the agent selects them.
