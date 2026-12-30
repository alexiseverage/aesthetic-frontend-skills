import os
import re
from html.parser import HTMLParser
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_repository_declares_root_mit_license():
    license_path = REPO_ROOT / "LICENSE"

    assert license_path.exists()
    text = license_path.read_text(encoding="utf-8")
    assert "MIT License" in text
    assert "Permission is hereby granted, free of charge" in text


def test_doctor_script_has_valid_bash_shebang_and_is_executable():
    doctor = REPO_ROOT / "scripts" / "doctor.sh"

    assert doctor.read_text(encoding="utf-8").splitlines()[0] == "#!/usr/bin/env bash"
    assert os.access(doctor, os.X_OK)


def test_python_validator_is_executable_for_direct_invocation():
    validator = REPO_ROOT / "scripts" / "validate_profile.py"

    assert validator.read_text(encoding="utf-8").splitlines()[0] == "#!/usr/bin/env python3"
    assert os.access(validator, os.X_OK)


def test_python_validation_dependencies_are_declared():
    requirements = REPO_ROOT / "requirements.txt"

    assert requirements.exists()
    names = {
        line.split("==", 1)[0].split(">=", 1)[0].strip().lower()
        for line in requirements.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    assert {"pyyaml", "jsonschema", "pytest"}.issubset(names)


def test_makefile_exposes_standard_tooling_targets():
    makefile = REPO_ROOT / "Makefile"

    assert makefile.exists()
    text = makefile.read_text(encoding="utf-8")
    assert ".PHONY:" in text
    for target in ("python-version", "doctor", "validate", "generated", "test", "check"):
        assert f"{target}:" in text


def test_make_check_runs_python_version_preflight():
    makefile = REPO_ROOT / "Makefile"

    text = makefile.read_text(encoding="utf-8")
    assert "python3 scripts/check_python_version.py" in text
    assert re.search(r"^check: python-version doctor validate audit generated test$", text, re.MULTILINE)


def test_make_check_enforces_strict_schema_and_audit_defaults():
    makefile = REPO_ROOT / "Makefile"

    text = makefile.read_text(encoding="utf-8")
    assert "python3 scripts/validate_profile.py --schema-mode strict" in text
    assert "python3 scripts/validate_dictionary.py --schema-mode strict" in text
    assert "python3 scripts/audit_aesthetic_schema.py --strict" in text
    assert re.search(r"^check: python-version doctor validate audit generated test$", text, re.MULTILINE)


def test_make_check_enforces_generated_artifact_freshness():
    makefile = (REPO_ROOT / "Makefile").read_text(encoding="utf-8")

    assert "generated:" in makefile
    assert "python3 scripts/generate_aesthetic_index.py --check" in makefile


def test_readme_covers_public_positioning_and_maintainer_workflow():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")

    required_phrases = [
        "turn named aesthetics into frontend design direction",
        "CSS custom properties",
        "design tokens",
        "implementation guidance",
        "Which skill should I use?",
        "Example prompts",
        "Data model",
        "Maintainer workflow",
        "Validation commands",
        "Quick install",
        "aesthetic-literacy",
        "aesthetic-application",
        "Python 3.10 or newer",
        "aesthetic-manifest.json",
        "public machine-readable integration contract",
    ]

    for phrase in required_phrases:
        assert phrase in readme


def test_readme_brand_links_to_site_with_a_small_logo_download():
    class BrandLogo(HTMLParser):
        def __init__(self):
            super().__init__()
            self.href = None
            self.links = []

        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if tag == "a":
                self.href = attrs.get("href")
            elif tag == "img" and attrs.get("alt") == "Aesthetic Frontend Skills":
                self.links.append((self.href, attrs["src"]))

        def handle_endtag(self, tag):
            if tag == "a":
                self.href = None

    logo = BrandLogo()
    logo.feed((REPO_ROOT / "README.md").read_text(encoding="utf-8"))
    assert logo.links, "README must include the linked project logo and its alt text"
    for destination, source in logo.links:
        assert destination == "https://aesthetic-design.art"
        assert 0 < (REPO_ROOT / source).stat().st_size < 1_000_000


def test_ci_runs_release_validation_and_skills_discovery():
    workflow = REPO_ROOT / ".github" / "workflows" / "check.yml"

    assert workflow.exists()
    text = workflow.read_text(encoding="utf-8")
    assert "make check" in text
    assert "python-version: '3.10'" in text
    assert "npx skills add . -l --full-depth" in text
    assert "/" + "home/" not in text
    assert "~/" + ".hermes/node/bin" not in text


def test_copilot_template_uses_skills_cli_name():
    text = (REPO_ROOT / "copilot-instructions.template.md").read_text(encoding="utf-8")

    assert "npx skills" in text
    assert "npx skill`" not in text


def test_python_test_artifacts_are_ignored():
    gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")

    assert "__pycache__/" in gitignore
    assert ".pytest_cache/" in gitignore


def test_public_markdown_uses_portable_examples():
    user_facing_roots = [
        REPO_ROOT / ".hermes" / "plans",
        REPO_ROOT / "knowledge",
        REPO_ROOT / "skills",
        REPO_ROOT / "README.md",
        REPO_ROOT / "copilot-instructions.template.md",
    ]
    blocked_patterns = [
        # Public source URLs can contain /home/; reject standalone local paths.
        re.compile(r"(?<![A-Za-z0-9./:-])/" + r"home/[A-Za-z0-9._-]+"),
        re.compile(r"(?<![A-Za-z0-9./:-])/" + r"Users/[A-Za-z0-9._-]+"),
        re.compile(r"~/Desktop\b"),
        re.compile(r"\b" + "another" + r"letter\b", re.IGNORECASE),
        re.compile(r"\btailscale\b|\btailnet\b|\.ts\.net\b", re.IGNORECASE),
        re.compile(r"workspace/" + "aesthetic", re.IGNORECASE),
    ]

    paths = []
    for root in user_facing_roots:
        if root.is_file():
            paths.append(root)
        elif root.exists():
            paths.extend(root.rglob("*.md"))
            paths.extend(root.rglob("*.json"))

    failures = []
    for path in sorted(paths):
        text = path.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), 1):
            if any(pattern.search(line) for pattern in blocked_patterns):
                failures.append(f"{path.relative_to(REPO_ROOT)}:{line_number}: {line}")

    assert not failures


def test_pr_and_main_check_the_latest_release_with_read_only_access():
    import yaml

    workflow = yaml.load((REPO_ROOT / ".github/workflows/check.yml").read_text(), Loader=yaml.BaseLoader)
    assert "pull_request" in workflow["on"] and "main" in workflow["on"]["push"]["branches"]
    assert workflow["permissions"] == {"contents": "read"}
    steps = workflow["jobs"]["validate"]["steps"]
    assert any("python3 scripts/compare_catalog.py --latest" in step.get("run", "")
               and "if" not in step and "continue-on-error" not in step for step in steps)
