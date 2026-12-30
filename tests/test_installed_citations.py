"""Reader journeys through a standalone installation of the distributed skills."""

import io
import json
import shutil
import subprocess
import sys
import tarfile
from collections import Counter
from pathlib import Path

import pytest

from scripts.validate_links import markdown_targets
from scripts.validation_common import RESEARCH_EXEMPTIONS

ROOT = Path(__file__).resolve().parents[1]
REVISION = "7dc483829105af89edf7b8d75594d5fafbb7439c"
BLOB = f"https://github.com/alexiseverage/aesthetic-frontend-skills/blob/{REVISION}/"
REVIEW = "800565f4c85101e2fc3de12558a278ead9d4244e"
REVIEW_BLOB = f"https://github.com/alexiseverage/aesthetic-frontend-skills/blob/{REVIEW}/knowledge/aesthetics/"


@pytest.fixture
def installed(tmp_path):
    return shutil.copytree(ROOT / "skills", tmp_path / "skills")


def test_shallow_checkout_instructions_fetch_every_installed_pin(installed):
    prefix = "https://github.com/alexiseverage/aesthetic-frontend-skills/blob/"
    pins = {
        target.removeprefix(prefix).split("/", 1)[0]
        for path in installed.rglob("*.md") if path.stem not in RESEARCH_EXEMPTIONS
        for target in markdown_targets(path.read_text()).destinations()
        if target.startswith(prefix)
    }
    for source in ("docs/citations/README.md", ".github/workflows/check.yml"):
        commands = {line.strip() for line in (ROOT / source).read_text().splitlines()}
        for pin in pins:
            assert f"git fetch --no-tags --depth=1 origin {pin}" in commands, source


def test_merge_editor_proposal_preserves_both_research_records(installed):
    entry = (installed / "aesthetic-literacy/aesthetics/three-way-merge-editors.md").read_text()
    targets = set(markdown_targets(entry).links)
    assert f"{BLOB}knowledge/aesthetics/three-way-merge-editors.md" in targets
    assert f"{REVIEW_BLOB}three-way-merge-editors.md#current-synthesis--2026-12-29" in targets
    motion = entry.split("**Motion**:")[1].split("**Spatial**")[0].lower()
    assert "propos" in motion and "stills" in motion and "keypress" in motion
    assert "Accept one headline with Enter" in entry


def test_lotto_reader_can_separate_the_sample_from_the_proposed_brush(installed):
    entry = (installed / "aesthetic-literacy/aesthetics/lotto.md").read_text()
    assert f"{REVIEW_BLOB}lotto.md#direct-media-audit" in markdown_targets(entry).links
    updated = "https://github.com/alexiseverage/aesthetic-frontend-skills/blob/9f87ced0569fb17257ca99a0e2a31146b9b50a26/"
    assert f"{updated}knowledge/aesthetics/lotto.md#independent-review-2026-12-29" in markdown_targets(entry).links
    scope = entry.split("## Scope")[1].split("## 7-Dimension Profile")[0].lower()
    for detail in ("35 designs", "50 stills", "south carolina", "ohio"):
        assert detail in scope
    assert "casino.md" in markdown_targets(entry).links
    guidance = entry.split("## Frontend / UI Guidance")[1].split("## CSS Translation")[0]
    assert "Serial Number" in guidance and "Junior Jumbo Bucks" in guidance
    assert "Reveal" in guidance and "key" in guidance
    for detail in ("four stills", "two wisconsin", "covered", "revealed", "20", "standard", "unverified"):
        assert detail in scope
    motion = entry.split("**Motion**:")[1].split("**Spatial**")[0].lower()
    for detail in ("proposed", "brush path", "click", "coverage", "keyboard", "reveal"):
        assert detail in motion


@pytest.mark.parametrize("source, destination", [
    ("quiet-luxury", "warm-minimalism"),
    ("scandi-noir", "classic-film-noir"),
])
def test_reader_can_follow_the_local_entry_offline(installed, source, destination):
    entries = installed / "aesthetic-literacy/aesthetics"
    assert f"{destination}.md" in markdown_targets((entries / f"{source}.md").read_text()).links
    assert (entries / f"{destination}.md").is_file()


@pytest.mark.parametrize("alias, slug, apply, audit, fragment", [
    ("DRTV offer screens", "infomercial-offer-screens",
     "package selector updates contents and total", "stable action/contact tier", "#live-home-shopping-graphics"),
    ("decorative abundance", "maximalism",
     "Start with a clear user path", "hierarchy, rhythm, and story", "#bounded-application-eclectic-fashion-house-maximalism"),
    ("Sanborn insurance atlas sheets", "sanborn-fire-insurance-maps",
     "original building tint", "keyed building footprints", ""),
    ("Anatomical fugitive sheets", "anatomical-flap-atlases",
     "show which layer is open", "stable surrounding context", ""),
    ("CK minimalism", "1990s-minimalism",
     "Lead with one excellent image", "room to inspect a focal object", "#direct-media-audit"),
    ("William Morris style", "arts-and-crafts",
     "visible construction", "Material-aware construction", "#direct-visual-research--2026-11-12"),
    ("Wiener Secession", "vienna-secession",
     "ornament as integrated structure", "Integrated lettering", "#direct-visual-research--2026-11-12"),
    ("Solari Departure Boards", "split-flap-departure-boards",
     "leave unchanged information readable", "a definite settled state", ""),
    ("clockwork automatons", "steampunk",
     "Seat the reading within a bezel", "legible mechanical assembly", ""),
    ("retrowave", "synthwave",
     "copy on stable dark surfaces", "a coherent nostalgic world", "#direct-media-audit"),
    ("clay UI", "claymorphism",
     "explicit labels, focus rings", "light/dark edge modeling", "#direct-media-audit"),
])
def test_choose_apply_and_audit_offline_then_follow_the_optional_citation(
    installed, alias, slug, apply, audit, fragment
):
    assert not (installed.parent / "knowledge").exists()
    for skill in ("aesthetic-literacy", "aesthetic-application", "aesthetic-audit"):
        assert "aesthetics/<slug>.md" in (installed / skill / "SKILL.md").read_text()

    literacy = installed / "aesthetic-literacy"
    index = (literacy / "references/aesthetic-index.md").read_text()
    row, = [row for row in index.splitlines() if alias in row]
    assert row.startswith(f"| `{slug}` |")
    entry = (literacy / f"aesthetics/{slug}.md").read_text()
    assert apply in entry.split("## Frontend / UI Guidance")[1]
    assert audit in entry.split("## Non-Negotiables")[1].split("## Connotation")[0]
    assert f"]({BLOB}knowledge/aesthetics/{slug}.md{fragment})" in entry


def check(installation, validator="installed_citations.py"):
    return subprocess.run(
        [sys.executable, ROOT / "scripts" / validator, installation],
        cwd=installation.parent, capture_output=True, text=True,
    )


def missing_migrations(installed):
    literacy = "skills/aesthetic-literacy"
    manifest = json.loads(subprocess.check_output(
        ["git", "show", f"{REVISION}:{literacy}/references/aesthetic-manifest.json"], cwd=ROOT,
    ))
    paths = [f"{literacy}/aesthetics/{entry['slug']}.md" for entry in manifest["entries"]
             if entry["slug"] not in RESEARCH_EXEMPTIONS]
    archive = subprocess.check_output(["git", "archive", REVISION, "--", *paths], cwd=ROOT)
    expected = Counter()
    actual = Counter()
    with tarfile.open(fileobj=io.BytesIO(archive)) as entries:
        for entry in entries:
            if not entry.isfile():
                continue
            released = entries.extractfile(entry).read().decode()
            for link in markdown_targets(released).links:
                if not link.startswith("../../../"):
                    continue
                target = link.removeprefix("../../../")
                # The two dated audits had incorrect section names in the release.
                if target in {
                    "knowledge/aesthetics/arts-and-crafts.md#research-updates--2026-11-12",
                    "knowledge/aesthetics/vienna-secession.md#research-updates--2026-11-12",
                }:
                    target = target.partition("#")[0] + "#direct-visual-research--2026-11-12"
                expected[entry.name, BLOB + target] += 1
            current = (installed.parent / entry.name).read_text()
            for target in markdown_targets(current).links:
                if target.startswith(BLOB):
                    actual[entry.name, target] += 1
    assert expected.total() == 262
    assert len({source for source, _ in expected}) == 259
    return expected - actual


def test_every_released_checkout_only_reference_still_reaches_the_same_work(installed):
    assert not missing_migrations(installed)


def test_migration_needs_a_real_citation_outside_examples(installed):
    source = "skills/aesthetic-literacy/aesthetics/1990s-minimalism.md"
    entry = installed.parent / source
    target = f"{BLOB}knowledge/aesthetics/1990s-minimalism.md#direct-media-audit"
    examples = f"""~~~~markdown
[Study]({target})
~~~
[ref]: {target}
~~~~
> ```md
> [Study]({target})
> ```

`[Study]({target})` and `[Study][ref]`

![Unused as a link]({target})

"""
    entry.write_text(examples + f"[ref]: <{target}>\n")
    assert missing_migrations(installed) == {(source, target): 1}

    entry.write_text(examples + f"[Study][ref]\n\n[ref]:\n  <{target}> 'Report'\n")
    assert not missing_migrations(installed)


def test_checkout_only_links_also_fail_outside_catalog_entries(installed):
    reference = installed / "aesthetic-literacy/references/aesthetic-index.md"
    reference.write_text(reference.read_text() + "\n[more](../../../knowledge/aesthetics/bauhaus.md)\n")
    result = check(installed)
    assert result.returncode != 0
    assert reference.name in result.stdout and "bauhaus.md" in result.stdout


def test_new_escape_fails_even_if_the_file_exists_in_the_checkout(installed):
    result = check(installed)
    assert result.returncode == 0, result.stdout + result.stderr

    entries = installed / "aesthetic-literacy/aesthetics"
    new = entries / "sanborn-fire-insurance-maps.md"
    new.write_text(new.read_text() + "\n[more](../../../knowledge/aesthetics/bauhaus.md)\n")
    result = check(installed)
    assert result.returncode != 0
    assert "sanborn-fire-insurance-maps" in result.stdout and "bauhaus.md" in result.stdout


@pytest.mark.parametrize("replacement, error", [
    ("missing.md", "missing research file"),
    ("1990s-minimalism.md#not-an-audit", "broken research anchor"),
])
def test_reader_must_reach_a_real_file_and_heading_at_the_revision(installed, replacement, error):
    entry = installed / "aesthetic-literacy/aesthetics/1990s-minimalism.md"
    entry.write_text(entry.read_text().replace("1990s-minimalism.md#direct-media-audit", replacement))
    result = check(installed)
    assert result.returncode != 0
    assert error in result.stdout and replacement in result.stdout


def test_preexisting_citations_are_verified_at_their_own_revision(installed):
    entry = installed / "aesthetic-literacy/aesthetics/wpa-poster-style.md"
    entry.write_text(entry.read_text().replace("#little-jessie-james", "#missing-heading"))
    result = check(installed)
    assert result.returncode != 0
    assert "broken research anchor" in result.stdout and "wpa-poster-style.md#missing-heading" in result.stdout


def test_application_cannot_depend_on_a_file_outside_its_installation(installed):
    reference = installed / "aesthetic-application/SKILL.md"
    reference.write_text(reference.read_text() + "\n[more](../../knowledge/aesthetics/bauhaus.md)\n")
    # Simulate a complete checkout. The file exists but a standalone install would lose it.
    knowledge = installed.parent / "knowledge/aesthetics"
    knowledge.mkdir(parents=True)
    (knowledge / "bauhaus.md").write_text("# Bauhaus")
    result = check(installed)
    assert result.returncode != 0 and "escapes validation root" in result.stdout


def test_a_missing_installation_is_not_a_clean_check(tmp_path):
    result = check(tmp_path / "skills")
    assert result.returncode != 0 and "No markdown files" in result.stdout


def test_heading_in_a_local_reference_must_be_available_offline(installed):
    template = installed / "aesthetic-application/assets/token-spec-template.md"
    template.write_text(template.read_text().replace("#typography-tokens", "#missing-tokens"))
    result = check(installed)
    assert result.returncode != 0 and "token-template.md#missing-tokens" in result.stdout


@pytest.mark.parametrize("validator", ["installed_citations.py", "validate_links.py"])
def test_reference_definition_must_resolve_within_the_install(installed, validator):
    entry = installed / "aesthetic-literacy/aesthetics/bauhaus.md"
    entry.write_text("""[Study][p]

```md
[example]: missing.md
[example](lost.md)
```

[p]: ../../../knowledge/aesthetics/bauhaus.md "Study"
""")
    result = check(installed, validator)
    assert result.returncode != 0
    assert "../../../knowledge/aesthetics/bauhaus.md" in result.stdout
    assert "missing.md" not in result.stdout and "lost.md" not in result.stdout


def test_example_headings_do_not_create_installed_anchors(installed):
    guide = installed / "aesthetic-literacy/SKILL.md"
    target = "references/canonical-entry-example.md#anti-patterns"
    guide.write_text(guide.read_text() + f"\n[Failures]({target})\n")
    result = check(installed)
    assert result.returncode != 0
    assert "broken local anchor" in result.stdout and target in result.stdout


@pytest.mark.parametrize("validator", ["installed_citations.py", "validate_links.py"])
def test_titled_and_multiline_links_cannot_leave_a_standalone_skill(tmp_path, validator):
    skill = tmp_path / "skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text("""[Single](../one.md 'Reader’s guide')
[Double](
  ../two.md
  "Study"
)
![Caption](<../three images.png> (Diagram))
[Source][ref]

[ref]:
  <../four notes.md>
  'Source'
""")
    result = check(skill, validator)
    assert result.returncode == 1
    for target in ("../one.md", "../two.md", "../three images.png", "../four notes.md"):
        assert f"escapes validation root in {skill / 'SKILL.md'}: {target}" in result.stdout


@pytest.mark.parametrize("validator", ["installed_citations.py", "validate_links.py"])
def test_escaped_punctuation_in_real_links_and_literal_examples(tmp_path, validator):
    skill = tmp_path / "skill"
    skill.mkdir()
    (skill / "guide(v1).md").write_text("# Study")
    guide = skill / "SKILL.md"
    guide.write_text(r"""[Study](guide\(v1\).md 'Reader\'s guide')
[See also](guide(v1).md)
\[Example](missing.md)
[Local][guide]

[guide]: guide\(v1\).md
""")
    result = check(skill, validator)
    assert result.returncode == 0, result.stdout

    guide.write_text(r"""[Escaped \] label](\.\./outside.md 'Reader\'s guide')
[External][source]

[source]: <\.\./notes.md>
""")
    result = check(skill, validator)
    assert result.returncode == 1
    assert "../outside.md" in result.stdout and "../notes.md" in result.stdout


@pytest.mark.parametrize("validator", ["installed_citations.py", "validate_links.py"])
def test_quoted_references_and_nested_labels_stay_within_the_install(tmp_path, validator):
    skill = tmp_path / "skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text("""[Study [PDF]](../outside.md "Source")
[![Diagram](diagram.png)](../evidence.md "Evidence")
[Read][ref]

> [ref]: ../quoted.md
> [unused]: ../unused.md

> ```md
> [Example](../fenced.md)
> [example]: ../definition.md
> ```

`[Example](../inline.md)`
""")
    result = check(skill, validator)
    assert result.returncode == 1
    for target in ("../outside.md", "../evidence.md", "../quoted.md", "../unused.md", "diagram.png"):
        assert target in result.stdout
    for example in ("fenced.md", "definition.md", "inline.md"):
        assert example not in result.stdout


def test_citation_count_tracks_each_use_of_a_shared_reference(tmp_path):
    target = f"{BLOB}knowledge/aesthetics/1990s-minimalism.md#direct-media-audit"
    (tmp_path / "SKILL.md").write_text(f"""[First][ref] and [Second][REF].

> [ref]: <{target}>
""")
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"2 citations at {REVISION}" in result.stdout


def test_unused_pins_are_checked_without_counting_as_reader_citations(tmp_path):
    (tmp_path / "SKILL.md").write_text(f"""[Study]({BLOB}knowledge/aesthetics/bauhaus.md)
[Compare]({BLOB}knowledge/aesthetics/1990s-minimalism.md)

[unused]: <{BLOB}knowledge/aesthetics/missing.md>
""")
    result = check(tmp_path)
    assert result.returncode == 1
    assert "missing research file" in result.stdout
    assert f"2 citations at {REVISION}" in result.stdout


def test_accented_citations_at_the_pinned_revision_decode_once(tmp_path):
    guide = tmp_path / "SKILL.md"
    guide.write_text(f"""[Literal]({REVIEW_BLOB}belle-epoque-posters.md#belle-époque-posters)
[Encoded]({REVIEW_BLOB}%62elle-epoque-posters.md#belle-%C3%A9poque-posters)
""")
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"2 citations at {REVIEW}" in result.stdout

    guide.write_text(f"""[Path]({REVIEW_BLOB}%2562elle-epoque-posters.md#belle-époque-posters)
[Fragment]({REVIEW_BLOB}belle-epoque-posters.md#belle-%25C3%25A9poque-posters)
""")
    result = check(tmp_path)
    assert result.returncode == 1
    assert "missing research file" in result.stdout and "%2562elle" in result.stdout
    assert "broken research anchor" in result.stdout and "%25C3%25A9" in result.stdout


def test_pinned_github_anchor_preserves_the_combining_acute(tmp_path):
    # GitHub's rendered permalink for DS05 at the review revision includes U+0301.
    guide = tmp_path / "SKILL.md"
    target = f"{REVIEW_BLOB}dungeon-synth.md#ds05--зорюшка--рабо"
    guide.write_text(f"[Literal]({target}\u0301р) and [encoded]({target}%CC%81р)\n")
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"2 citations at {REVIEW}" in result.stdout

    guide.write_text(f"[Missing accent]({target}р)\n")
    result = check(tmp_path)
    assert result.returncode == 1
    assert "broken research anchor" in result.stdout and "#ds05--" in result.stdout


def test_list_example_does_not_hide_headings_or_citations(tmp_path):
    guide = tmp_path / "SKILL.md"
    guide.write_text(f"""- ```md
  ## Real
  [Example]({REVIEW_BLOB}missing.md)
  ```

## Real
## Real

[First](#real) and [second](#real-1)
[Study]({REVIEW_BLOB}belle-epoque-posters.md#belle-époque-posters)
[Audit]({REVIEW_BLOB}belle-epoque-posters.md#direct-media-audit)
""")
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"2 citations at {REVIEW}" in result.stdout

    guide.write_text(guide.read_text() + "\n[Third](#real-2)\n")
    result = check(tmp_path)
    assert result.returncode == 1
    assert "broken local anchor" in result.stdout and "#real-2" in result.stdout


def test_local_accented_heading_excludes_frontmatter(tmp_path):
    (tmp_path / "Café#1.md").write_text("---\nname: Guide\n---\n# Café\n")
    guide = tmp_path / "SKILL.md"
    guide.write_text("[Guide](Caf%C3%A9%231.md#café)\n")
    result = check(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr

    guide.write_text("[Metadata](Café%231.md#name-guide)\n")
    result = check(tmp_path)
    assert result.returncode == 1
    assert "broken local anchor" in result.stdout and "#name-guide" in result.stdout
