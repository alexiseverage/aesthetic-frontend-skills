import subprocess
import sys
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]


def run_validator(script_name: str, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / script_name), *args],
        cwd=cwd or REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


def write_skill(root: Path, name: str, frontmatter: str, body: str = "Use this skill for tests.\n") -> Path:
    skill_dir = root / "skills" / name
    skill_dir.mkdir(parents=True)
    path = skill_dir / "SKILL.md"
    path.write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")
    return path


def write_dictionary_entry(root: Path, filename: str, frontmatter: str, body: str) -> Path:
    dictionary_dir = root / "skills" / "aesthetic-literacy" / "aesthetics"
    dictionary_dir.mkdir(parents=True, exist_ok=True)
    path = dictionary_dir / filename
    path.write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")
    return path


VALID_DICTIONARY_BODY = """**Palette**: red, blue

**Type**: geometric sans

**Texture**: smooth

**Shape**: circles

**Motion**: subtle fades

**Spatial**: layered

**Cultural markers**: test markers

**Non-negotiables**: required features

**Connotation**: optimistic
"""


def write_profile(root: Path, filename: str, frontmatter: str, body: str = "# Test profile\n") -> Path:
    profiles_dir = root / "knowledge" / "aesthetics"
    profiles_dir.mkdir(parents=True, exist_ok=True)
    path = profiles_dir / filename
    path.write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")
    return path


def test_validate_skills_accepts_valid_skill_fixture(tmp_path: Path):
    write_skill(
        tmp_path,
        "valid-skill",
        "name: valid-skill\ndescription: Valid test skill.\nmetadata:\n  hermes:\n    tags: [test]\n    related_skills: []\n",
    )

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "1/1 skills valid" in result.stdout


def test_validate_skills_rejects_missing_frontmatter(tmp_path: Path):
    skill_dir = tmp_path / "skills" / "missing-frontmatter"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("name: missing-frontmatter\n", encoding="utf-8")

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 1
    assert "missing YAML frontmatter" in result.stdout


def test_validate_skills_rejects_directory_name_mismatch(tmp_path: Path):
    write_skill(tmp_path, "directory-name", "name: other-name\ndescription: Valid test skill.\n")

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 1
    assert "does not match parent directory" in result.stdout


def test_validate_skills_rejects_long_description(tmp_path: Path):
    write_skill(tmp_path, "long-description", f"name: long-description\ndescription: {'x' * 1025}\n")

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 1
    assert "description is longer than 1024 characters" in result.stdout


def test_validate_skills_rejects_empty_body(tmp_path: Path):
    write_skill(tmp_path, "empty-body", "name: empty-body\ndescription: Valid test skill.\n", body="")

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 1
    assert "body is empty" in result.stdout


def test_validate_skills_rejects_invalid_metadata_shape(tmp_path: Path):
    write_skill(
        tmp_path,
        "bad-metadata",
        "name: bad-metadata\ndescription: Valid test skill.\nmetadata:\n  hermes:\n    tags: test\n",
    )

    result = run_validator("validate_skills.py", str(tmp_path / "skills"))

    assert result.returncode == 1
    assert "metadata.hermes.tags must be an array of strings" in result.stdout


def test_strict_dictionary_accepts_shipped_y2k_by_itself_and_in_its_catalog():
    dictionary = REPO_ROOT / "skills" / "aesthetic-literacy" / "aesthetics"
    selected = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(dictionary / "y2k.md"))
    assert selected.returncode == 0, selected.stdout + selected.stderr
    assert "OK    y2k.md (entry)" in selected.stdout
    assert "1 full entries checked" in selected.stdout

    catalog = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(dictionary))
    assert catalog.returncode == 0, catalog.stdout + catalog.stderr
    assert "OK    y2k.md (entry)" in catalog.stdout
    assert "OK    early-internet.md (entry)" in catalog.stdout


@pytest.mark.parametrize("problem", ["collision", "missing reference"])
def test_strict_dictionary_reports_selected_entry_problem(tmp_path: Path, problem: str):
    aliases = "[Shared Name]" if problem == "collision" else "[]"
    subsets = "[unknown]" if problem == "missing reference" else "[]"
    selected = write_dictionary_entry(
        tmp_path, "selected.md",
        f"slug: selected\nlabel: Selected\nfamily: test\nera: modern\naliases: {aliases}\n"
        f"status: canonical\nevidence_level: standard\nrelated: [sibling]\nsubsets: {subsets}\n",
        VALID_DICTIONARY_BODY + "\n## Scope\n## 7-Dimension Profile\n## Related / Subsets\n"
        "## Frontend / UI Guidance\n## CSS Translation\n## Typography / Fonts\n"
        "## Cultural / Ethical Notes\n## Anti-Patterns\n",
    )
    write_dictionary_entry(
        tmp_path, "sibling.md", "slug: sibling\nlabel: Shared-Name\nfamily: test\n", "",
    )
    result = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))
    assert result.returncode == 1
    assert "FAIL  selected.md" in result.stdout
    if problem == "missing reference":
        assert "Field 'subsets' references unknown dictionary slug: 'unknown'" in result.stdout
    else:
        assert "Identity 'shared name' conflicts across canonical owners" in result.stdout
        assert "selected.md field 'aliases[0]'" in result.stdout
        assert "sibling.md field 'label'" in result.stdout
    assert "unknown dictionary slug: 'sibling'" not in result.stdout
    assert "FAIL  sibling.md" not in result.stdout
    assert "Missing required body label" not in result.stdout


@pytest.mark.parametrize("field", ["redirect", "related", "subsets"])
@pytest.mark.parametrize("contents", [
    "---\nslug: [unterminated\n---\n",
    "# Placeholder\n",
    "---\nslug: target\n---\n",
    "---\nslug: different\nlabel: Different\nfamily: test\n---\n",
])
def test_selected_reference_needs_a_matching_dictionary_entry(tmp_path: Path, field: str, contents: str):
    selected = write_selected_reference(tmp_path, field, "target")
    (selected.parent / "target.md").write_text(contents, encoding="utf-8")

    result = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))

    assert result.returncode == 1, result.stdout
    assert "FAIL  selected.md" in result.stdout and "'target'" in result.stdout
    assert ("Redirect target" if field == "redirect" else f"Field '{field}'") in result.stdout
    assert "FAIL  target.md" not in result.stdout


def write_selected_reference(root: Path, field: str, target: str) -> Path:
    if field in {"redirect", "superseded_by"}:
        return write_dictionary_entry(
            root, "selected.md", f"slug: selected\nlabel: Selected\nfamily: test\n{field}: {target}\n", "",
        )
    return write_dictionary_entry(
        root, "selected.md", "slug: selected\nlabel: Selected\nfamily: test\n"
        "era: modern\naliases: []\nstatus: canonical\nevidence_level: standard\n"
        f"related: [{target if field == 'related' else ''}]\nsubsets: [{target if field == 'subsets' else ''}]\n",
        VALID_DICTIONARY_BODY + "\n## Scope\n## 7-Dimension Profile\n## Related / Subsets\n"
        "## Frontend / UI Guidance\n## CSS Translation\n## Typography / Fonts\n"
        "## Cultural / Ethical Notes\n## Anti-Patterns\n",
    )


@pytest.mark.parametrize("field", ["superseded_by", "related", "subsets"])
@pytest.mark.parametrize("end", ["missing", "cycle", "empty redirect"])
def test_selected_reference_requires_a_resolvable_target(tmp_path: Path, field: str, end: str):
    selected = write_selected_reference(tmp_path, field, "old-name")
    write_dictionary_entry(
        tmp_path, "old-name.md", "slug: old-name\nlabel: Old Name\nfamily: test\nredirect: next\n", "",
    )
    if end != "missing":
        target = "old-name" if end == "cycle" else "''"
        write_dictionary_entry(
            tmp_path, "next.md", f"slug: next\nlabel: Next\nfamily: test\nsuperseded_by: {target}\n", "",
        )

    result = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))

    assert result.returncode == 1, result.stdout
    assert "FAIL  selected.md" in result.stdout and "'old-name'" in result.stdout
    if field != "superseded_by":
        assert f"Field '{field}'" in result.stdout
    assert "FAIL  old-name.md" not in result.stdout


@pytest.mark.parametrize(("field", "target", "valid"), [
    ("superseded_by", "old-name", True),
    ("related", "old-name", True),
    ("subsets", "canonical", True),
    ("subsets", "old-name", False),
])
def test_only_subsets_require_their_own_canonical_slug(tmp_path: Path, field: str, target: str, valid: bool):
    selected = write_selected_reference(tmp_path, field, target)
    write_dictionary_entry(
        tmp_path, "old-name.md", "slug: old-name\nlabel: Old Name\nfamily: test\nredirect: canonical\n", "",
    )
    write_dictionary_entry(
        tmp_path, "canonical.md", "slug: canonical\nlabel: Canonical\nfamily: test\n", VALID_DICTIONARY_BODY,
    )
    result = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))
    if valid:
        assert result.returncode == 0, result.stdout + result.stderr
    else:
        assert result.returncode == 1, result.stdout
        assert "FAIL  selected.md" in result.stdout and "Field 'subsets'" in result.stdout
        assert "'old-name'" in result.stdout and "'canonical'" in result.stdout


def test_unrelated_invalid_siblings_do_not_change_single_file_diagnostics(tmp_path: Path):
    selected = write_dictionary_entry(
        tmp_path, "legacy.md", "slug: legacy\nlabel: Legacy\nfamily: test\nredirect: canonical\n", "",
    )
    write_dictionary_entry(
        tmp_path, "canonical.md", "slug: canonical\nlabel: Canonical\nfamily: test\n", VALID_DICTIONARY_BODY,
    )
    before = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))
    assert before.returncode == 0, before.stdout + before.stderr

    for slug in ("alpha", "beta"):
        write_dictionary_entry(
            tmp_path, f"{slug}.md", f"slug: {slug}\nlabel: Conflicting Label\nfamily: test\n", "",
        )
    write_dictionary_entry(tmp_path, "malformed.md", "label: [unterminated\n", "")

    after = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected))
    assert (after.returncode, after.stdout, after.stderr) == (before.returncode, before.stdout, before.stderr)

    catalog = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(selected.parent))
    assert catalog.returncode == 1
    assert "OK    legacy.md (redirect)" in catalog.stdout
    for slug in ("canonical", "alpha", "beta", "malformed"):
        assert f"FAIL  {slug}.md" in catalog.stdout
    assert "4 dictionary entries failed" in catalog.stdout
    assert "conflicts across canonical owners" in catalog.stdout
    assert not catalog.stderr


def test_validate_dictionary_accepts_full_entry_and_counts_redirects(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "good-entry.md",
        "slug: good-entry\nlabel: Good Entry\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "redirect-entry.md",
        "slug: redirect-entry\nlabel: Redirect Entry\nfamily: test-family\nredirect: good-entry\nsuperseded_by: good-entry\n",
        "> Superseded by good-entry.\n",
    )

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 full entries valid" in result.stdout
    assert "1 redirects valid" in result.stdout


def test_validate_dictionary_counts_failed_redirects_separately(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "good-entry.md",
        "slug: good-entry\nlabel: Good Entry\nfamily: test-family\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "bad-redirect.md",
        "slug: bad-redirect\nlabel: Bad Redirect\nfamily: test-family\nredirect: ''\n",
        "> Missing redirect target.\n",
    )

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "1 full entries valid" in result.stdout
    assert "0 redirects valid" in result.stdout
    assert "1 redirects failed" in result.stdout


def test_validate_dictionary_rejects_slug_filename_mismatch(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "filename-slug.md",
        "slug: different-slug\nlabel: Filename Slug\nfamily: test-family\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "does not match filename" in result.stdout


def test_validate_dictionary_rejects_missing_required_frontmatter(tmp_path: Path):
    write_dictionary_entry(tmp_path, "missing-family.md", "slug: missing-family\nlabel: Missing Family\n", VALID_DICTIONARY_BODY)

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "Missing required field: 'family'" in result.stdout


def test_validate_dictionary_rejects_missing_dimension_labels(tmp_path: Path):
    body = VALID_DICTIONARY_BODY.replace("**Motion**: subtle fades\n\n", "")
    write_dictionary_entry(tmp_path, "missing-motion.md", "slug: missing-motion\nlabel: Missing Motion\nfamily: test-family\n", body)

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "Missing required body label: '**Motion**:'" in result.stdout


def test_validate_dictionary_rejects_missing_non_negotiables_and_connotation(tmp_path: Path):
    body = VALID_DICTIONARY_BODY.replace("**Non-negotiables**: required features\n\n", "").replace("**Connotation**: optimistic\n", "")
    write_dictionary_entry(tmp_path, "missing-contract.md", "slug: missing-contract\nlabel: Missing Contract\nfamily: test-family\n", body)

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "Missing required body label: '**Non-negotiables**:'" in result.stdout
    assert "Missing required body label: '**Connotation**:'" in result.stdout


def test_validate_dictionary_warning_mode_reports_target_schema_gaps_without_failing(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "legacy-entry.md",
        "slug: legacy-entry\nlabel: Legacy Entry\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator(
        "validate_dictionary.py",
        "--schema-mode",
        "warn",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "WARN  legacy-entry.md" in result.stdout
    assert "Missing target frontmatter field: 'era'" in result.stdout
    assert "Missing target body section: '## Scope'" in result.stdout
    assert "target-schema warning" in result.stdout


def test_validate_dictionary_strict_mode_fails_target_schema_gaps(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "legacy-entry.md",
        "slug: legacy-entry\nlabel: Legacy Entry\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator(
        "validate_dictionary.py",
        "--schema-mode",
        "strict",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "Missing target frontmatter field: 'status'" in result.stdout
    assert "Missing target body section: '## Frontend / UI Guidance'" in result.stdout


def test_validate_dictionary_strict_mode_rejects_unknown_evidence_level(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "unknown-evidence.md",
        "slug: unknown-evidence\nlabel: Unknown Evidence\nfamily: test-family\nera: contemporary\naliases: []\nstatus: canonical\nevidence_level: researched\nrelated: []\nsubsets: []\n",
        """## Scope

## 7-Dimension Profile

**Palette**: red

**Type**: sans

**Texture**: smooth

**Shape**: circles

**Motion**: fades

**Spatial**: layered

**Cultural markers**: test

## Non-Negotiables

**Non-negotiables**: required features

## Connotation

## Related / Subsets

## Frontend / UI Guidance

## CSS Translation

## Typography / Fonts

## Cultural / Ethical Notes

## Anti-Patterns
""",
    )

    result = run_validator(
        "validate_dictionary.py",
        "--schema-mode",
        "strict",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "Field 'evidence_level' must be one of: limited, standard" in result.stdout


@pytest.mark.parametrize(
    ("section", "missing"),
    [
        ("", None),
        ("## Image-Making / Art Direction\n**Source observation**: Ink on stock.\n"
         "**Proposed adaptation**: Crop the print above its caption.\n", None),
        ("## Image-Making / Art Direction\n**Source observation**: Ink on stock.\n"
         "**Proposed adaptation**:  \n", "Proposed adaptation"),
        ("## Image-Making / Art Direction\n**Proposed adaptation**: Crop the print.\n"
         "## Other notes\n**Source observation**: An unrelated note.\n", "Source observation"),
        ("## Information Structure / Interaction\n**Source observation**: All lanes share a ruler.\n"
         "**Proposed adaptation**: Step to the next edge on that ruler.\n", None),
        ("## Information Structure / Interaction\n**Proposed adaptation**: Add a service filter.\n"
         "## Image-Making / Art Direction\n**Source observation**: Ink on stock.\n"
         "**Proposed adaptation**: Crop the print.\n", "Source observation"),
    ],
)
def test_optional_guidance_in_strict_dictionary(tmp_path: Path, section: str, missing: str | None):
    path = write_dictionary_entry(
        tmp_path, "print-study.md",
        "slug: print-study\nlabel: Print Study\nfamily: test\nera: modern\naliases: []\n"
        "status: canonical\nevidence_level: standard\nrelated: []\nsubsets: []\n",
        VALID_DICTIONARY_BODY + "\n## Scope\n## 7-Dimension Profile\n## Related / Subsets\n"
        "## Frontend / UI Guidance\n## CSS Translation\n## Typography / Fonts\n"
        "## Cultural / Ethical Notes\n## Anti-Patterns\n" + section,
    )

    result = run_validator("validate_dictionary.py", "--schema-mode", "strict", str(path))
    if missing is None:
        assert result.returncode == 0, result.stdout
    else:
        assert result.returncode == 1, result.stdout
        heading = section.splitlines()[0].removeprefix("## ")
        assert f"Section '{heading}' requires a non-empty '{missing}'" in result.stdout


def test_validate_dictionary_rejects_redirect_target_that_does_not_exist(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "bad-redirect.md",
        "slug: bad-redirect\nlabel: Bad Redirect\nfamily: test-family\nredirect: missing-entry\nsuperseded_by: missing-entry\n",
        "> Superseded by missing-entry.\n",
    )

    result = run_validator("validate_dictionary.py", str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"))

    assert result.returncode == 1
    assert "Redirect target 'missing-entry' does not exist" in result.stdout


def test_validate_dictionary_rejects_duplicate_normalized_canonical_labels(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "alpha.md",
        "slug: alpha\nlabel: Shared Label\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "beta.md",
        "slug: beta\nlabel: SHARED   LABEL\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "Identity 'shared label' conflicts across canonical owners" in result.stdout
    assert "alpha.md field 'label'" in result.stdout
    assert "beta.md field 'label'" in result.stdout


def test_validate_dictionary_rejects_alias_to_alias_collision(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "alpha.md",
        "slug: alpha\nlabel: Alpha\nfamily: test-family\naliases: [Shared Name]\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "beta.md",
        "slug: beta\nlabel: Beta\nfamily: test-family\naliases: [shared-name]\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "alpha.md field 'aliases[0]'" in result.stdout
    assert "beta.md field 'aliases[0]'" in result.stdout


def test_validate_dictionary_rejects_alias_to_slug_and_label_collisions(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "alpha-name.md",
        "slug: alpha-name\nlabel: Alpha Display\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "beta.md",
        "slug: beta\nlabel: Beta Display\nfamily: test-family\naliases: [Alpha Name, Gamma Display]\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "gamma.md",
        "slug: gamma\nlabel: Gamma Display\nfamily: test-family\naliases: []\n",
        VALID_DICTIONARY_BODY,
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "alpha-name.md field 'slug'" in result.stdout
    assert "beta.md field 'aliases[0]'" in result.stdout
    assert "beta.md field 'aliases[1]'" in result.stdout
    assert "gamma.md field 'label'" in result.stdout


def test_validate_dictionary_rejects_self_redirect(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "self.md",
        "slug: self\nlabel: Self\nfamily: test-family\nredirect: self\n",
        "> Redirect.\n",
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "Self-redirect: self.md field 'redirect' targets its own slug 'self'" in result.stdout


@pytest.mark.parametrize(
    "name",
    ["Grid road", "Legacy name", "Alpha", "First style", "Alternative", "Beta", "Road grid"],
)
def test_variant_names_cannot_shadow_another_lookup(tmp_path: Path, name: str):
    entry = write_dictionary_entry(
        tmp_path, "alpha.md",
        "slug: alpha\nlabel: First Style\nfamily: test\naliases: [Alternative]\n"
        "variants:\n  - {name: Grid-Road, emphasis: Vanishing point}\n"
        f"  - {{name: {name}, emphasis: Stable foreground}}\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path, "legacy-name.md",
        "slug: legacy-name\nlabel: Legacy style\nfamily: test\nredirect: alpha\n",
        "See alpha.\n",
    )
    write_dictionary_entry(
        tmp_path, "beta.md",
        "slug: beta\nlabel: Beta\nfamily: test\n"
        "variants: [{name: Road-Grid, emphasis: Offset lanes}]\n",
        VALID_DICTIONARY_BODY,
    )
    result = run_validator("validate_dictionary.py", str(entry.parent))
    assert result.returncode == 1, result.stdout
    assert name.casefold() in result.stdout
    assert "alpha.md" in result.stdout and "variants[1]" in result.stdout


def test_validate_dictionary_rejects_redirect_cycle(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "alpha.md",
        "slug: alpha\nlabel: Alpha\nfamily: test-family\nredirect: beta\n",
        "> Redirect.\n",
    )
    write_dictionary_entry(
        tmp_path,
        "beta.md",
        "slug: beta\nlabel: Beta\nfamily: test-family\nredirect: alpha\n",
        "> Redirect.\n",
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 1
    assert "Redirect cycle detected" in result.stdout
    assert "alpha.md field 'redirect' -> 'beta'" in result.stdout
    assert "beta.md field 'redirect' -> 'alpha'" in result.stdout


@pytest.mark.parametrize(
    "declaration",
    [
        "variants: null",
        "variants: [Outrun]",
        "variants: [{name: Outrun}]",
        "variants: [{name: '!!!', emphasis: Quiet foreground}]",
        "variants: [{name: Outrun, emphasis: ' '}]",
        "redirect: beta\nvariants: [{name: Outrun, emphasis: Receding grid}]",
    ],
)
def test_variant_requires_a_lookup_name_emphasis_and_canonical_parent(tmp_path: Path, declaration: str):
    entry = write_dictionary_entry(
        tmp_path, "alpha.md",
        f"slug: alpha\nlabel: Alpha\nfamily: test\n{declaration}\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path, "beta.md", "slug: beta\nlabel: Beta\nfamily: test\n", VALID_DICTIONARY_BODY,
    )
    result = run_validator("validate_dictionary.py", str(entry.parent))
    assert result.returncode == 1 and "variants" in result.stdout, result.stdout


def test_validate_dictionary_accepts_redirect_chain_and_same_owner_identity(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "canonical.md",
        "slug: canonical\nlabel: Canonical\nfamily: test-family\naliases: [Legacy Name]\n",
        VALID_DICTIONARY_BODY,
    )
    write_dictionary_entry(
        tmp_path,
        "legacy-name.md",
        "slug: legacy-name\nlabel: Legacy Name Redirect\nfamily: test-family\nredirect: canonical\n",
        "> Redirect.\n",
    )
    write_dictionary_entry(
        tmp_path,
        "older-name.md",
        "slug: older-name\nlabel: Older Name\nfamily: test-family\nredirect: legacy-name\n",
        "> Redirect.\n",
    )

    result = run_validator(
        "validate_dictionary.py",
        str(tmp_path / "skills" / "aesthetic-literacy" / "aesthetics"),
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "2 redirects valid" in result.stdout


def test_validate_profile_accepts_valid_profile_with_aliases(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "valid-profile.md",
        "slug: valid-profile\nlabel: Valid Profile\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: true\naliases: [\"valid alias\"]\n",
    )

    result = run_validator("validate_profile.py", str(path))

    assert result.returncode == 0, result.stdout + result.stderr


def test_validate_profile_rejects_missing_frontmatter_by_default(tmp_path: Path):
    profiles_dir = tmp_path / "knowledge" / "aesthetics"
    profiles_dir.mkdir(parents=True)
    path = profiles_dir / "plain.md"
    path.write_text("# Plain markdown\n", encoding="utf-8")

    result = run_validator("validate_profile.py", str(path))

    assert result.returncode == 1
    assert "no YAML frontmatter found" in result.stdout


def test_validate_profile_can_allow_missing_frontmatter_explicitly(tmp_path: Path):
    profiles_dir = tmp_path / "knowledge" / "aesthetics"
    profiles_dir.mkdir(parents=True)
    path = profiles_dir / "plain.md"
    path.write_text("# Plain markdown\n", encoding="utf-8")

    result = run_validator("validate_profile.py", "--allow-missing-frontmatter", str(path))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "SKIP" in result.stdout


def test_validate_profile_rejects_aliases_that_are_not_array_of_strings(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "bad-aliases.md",
        "slug: bad-aliases\nlabel: Bad Aliases\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: true\naliases: bad alias\n",
    )

    result = run_validator("validate_profile.py", str(path))

    assert result.returncode == 1
    assert "aliases" in result.stdout


def test_validate_profile_rejects_evidence_level_image_count_mismatch(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "bad-evidence.md",
        "slug: bad-evidence\nlabel: Bad Evidence\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 9\nevidence_level: standard\nnew_aesthetic: true\n",
    )

    result = run_validator("validate_profile.py", str(path))

    assert result.returncode == 1
    assert "standard evidence requires image_count >= 10" in result.stdout


def test_validate_profile_rejects_last_updated_before_first_researched(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "bad-dates.md",
        "slug: bad-dates\nlabel: Bad Dates\nfirst_researched: '2026-06-03'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 5\nevidence_level: limited\nnew_aesthetic: true\n",
    )

    result = run_validator("validate_profile.py", str(path))

    assert result.returncode == 1
    assert "last_updated must be on or after first_researched" in result.stdout


def test_validate_profile_warning_mode_reports_target_sections_without_failing(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "legacy-profile.md",
        "slug: legacy-profile\nlabel: Legacy Profile\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: true\naliases: []\n",
    )

    result = run_validator("validate_profile.py", "--schema-mode", "warn", str(path))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "WARN  legacy-profile.md" in result.stdout
    assert "Missing target body section: '## Dimension Synthesis'" in result.stdout
    assert "target-schema warning" in result.stdout


def test_validate_profile_strict_mode_fails_missing_target_sections(tmp_path: Path):
    path = write_profile(
        tmp_path,
        "legacy-profile.md",
        "slug: legacy-profile\nlabel: Legacy Profile\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: true\naliases: []\n",
    )

    result = run_validator("validate_profile.py", "--schema-mode", "strict", str(path))

    assert result.returncode == 1
    assert "Missing target body section: '## Research Updates'" in result.stdout


def test_aesthetic_schema_audit_reports_dictionary_profile_mismatches(tmp_path: Path):
    write_dictionary_entry(
        tmp_path,
        "shared-entry.md",
        "slug: shared-entry\nlabel: Dictionary Label\nfamily: test-family\nera: contemporary\naliases: [\"dictionary alias\"]\nstatus: canonical\nevidence_level: legacy\nrelated: []\nsubsets: []\n",
        """## Scope

## 7-Dimension Profile

**Palette**: red

**Type**: sans

**Texture**: smooth

**Shape**: circles

**Motion**: fades

**Spatial**: layered

**Cultural markers**: test

## Non-Negotiables

**Non-negotiables**: required features

## Connotation

## Related / Subsets

## Frontend / UI Guidance

## CSS Translation

## Typography / Fonts

## Cultural / Ethical Notes

## Anti-Patterns
""",
    )
    write_dictionary_entry(
        tmp_path,
        "dictionary-only.md",
        "slug: dictionary-only\nlabel: Dictionary Only\nfamily: test-family\n",
        VALID_DICTIONARY_BODY,
    )
    write_profile(
        tmp_path,
        "shared-entry.md",
        "slug: shared-entry\nlabel: Profile Label\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: false\naliases: [\"profile alias\"]\n",
        """## Dimension Synthesis

## Image Descriptions

## Analysis

## Connections

## Research Updates
""",
    )
    write_profile(
        tmp_path,
        "profile-only.md",
        "slug: profile-only\nlabel: Profile Only\nfirst_researched: '2026-06-01'\nlast_updated: '2026-06-02'\nsource: mixed\nimage_count: 10\nevidence_level: standard\nnew_aesthetic: false\naliases: []\n",
    )

    result = run_validator("audit_aesthetic_schema.py", "--root", str(tmp_path))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "dictionary/profile mismatch for shared-entry: label" in result.stdout
    assert "dictionary/profile mismatch for shared-entry: evidence_level" in result.stdout
    assert "dictionary entry has no research profile: dictionary-only" in result.stdout
    assert "research profile has no dictionary entry: profile-only" in result.stdout


def test_validate_links_accepts_existing_relative_markdown_and_image_paths(tmp_path: Path):
    docs = tmp_path / "docs"
    images = tmp_path / "screenshots"
    docs.mkdir()
    images.mkdir()
    (docs / "target.md").write_text("# Target\n", encoding="utf-8")
    (images / "shot.png").write_text("not really an image", encoding="utf-8")
    (docs / "source.md").write_text("[Target](target.md)\n![Shot](../screenshots/shot.png)\n", encoding="utf-8")

    result = run_validator("validate_links.py", str(tmp_path))

    assert result.returncode == 0, result.stdout + result.stderr
    assert "markdown files checked" in result.stdout


def test_validate_links_rejects_broken_relative_paths(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "source.md").write_text("[Missing](missing.md)\n![Missing Shot](../screenshots/missing.png)\n", encoding="utf-8")

    result = run_validator("validate_links.py", str(tmp_path))

    assert result.returncode == 1
    assert "broken relative link" in result.stdout
    assert "missing.png" in result.stdout


def test_validate_links_rejects_absolute_filesystem_paths(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "source.md").write_text("[Host File](/etc/passwd)\n", encoding="utf-8")

    result = run_validator("validate_links.py", str(tmp_path))

    assert result.returncode == 1
    assert "absolute filesystem path" in result.stdout


def test_validate_links_rejects_paths_that_escape_root(tmp_path: Path):
    outside = tmp_path.parent / "outside.md"
    outside.write_text("# Outside\n", encoding="utf-8")
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "source.md").write_text("[Outside](../../outside.md)\n", encoding="utf-8")

    result = run_validator("validate_links.py", str(tmp_path))

    assert result.returncode == 1
    assert "escapes validation root" in result.stdout
