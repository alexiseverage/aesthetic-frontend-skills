import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from shutil import copy, copytree

import pytest


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.elements = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def tags(self, name):
        return [attrs for tag, attrs in self.elements if tag == name]


@pytest.fixture(scope="module")
def preview(tmp_path_factory):
    destination = tmp_path_factory.mktemp("wiki-preview") / "risograph.html"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/render_risograph_preview.py"), str(destination)],
        check=True,
        cwd=destination.parent,
    )
    return destination.read_text(encoding="utf-8")


def work(preview, slug):
    return re.search(rf'<article id="{slug}"[^>]*>(.*?)</article>', preview, re.S)[1]


def test_link_only_works_trace_to_the_view_without_exposing_its_media(preview):
    for slug, view, source in [
        (
            "pencils",
            "risotto-8196558749955-1",
            "https://risottostudio.com/products/pencils-pop-collection-editioned-a3-print",
        ),
        (
            "face",
            "hato-14611085721983-1",
            "https://hatopress.net/products/face-artist-print-by-masanao-hirayama",
        ),
    ]:
        article = work(preview, slug)
        page = Page(article)
        assert view in article
        assert "Link only" in article
        assert not any(page.tags(tag) for tag in ("img", "video", "source", "svg", "iframe", "object", "embed"))
        assert [a["href"] for a in page.tags("a") if a["href"].startswith("https:")] == [source]
        assert not any("download" in a for a in page.tags("a"))

    assert "cdn.shopify.com" not in preview


def test_only_the_cleared_photo_and_original_diagram_are_embedded(preview):
    page = Page(preview)
    photo, diagram = page.tags("img")
    assert photo["src"].startswith("data:image/jpeg;base64,")
    assert diagram["src"].startswith("data:image/png;base64,")
    assert "rollers" in photo["alt"]
    assert "overlap" in diagram["alt"]
    photo_record = work(preview, "inside-of-risograph")
    diagram_record = work(preview, "closure-guide")
    assert "Tapiruss" in photo_record
    assert "Display cleared" in photo_record
    assert "2026-12-08" in photo_record
    assert "CC BY-SA 4.0" in photo_record
    assert "Production reuse" in photo_record
    assert "Original diagram" in diagram_record
    assert "MIT License" in diagram_record


def test_navigation_connects_the_current_synthesis_to_records_and_corrections(preview):
    page = Page(preview)
    ids = [attrs["id"] for _, attrs in page.elements if "id" in attrs]
    anchors = [a["href"] for a in page.tags("a")]
    assert len(set(ids)) == len(ids)
    assert all(anchor[1:] in ids for anchor in anchors if anchor.startswith("#"))
    assert ids.index("synthesis") < ids.index("corrections")
    assert "#claim-riso-pencils-stock" in anchors
    assert "#pencils" in anchors
    assert "#claim-riso-closure-proof" in anchors
    assert any("issues/new?title=Risograph+research+correction" in anchor for anchor in anchors)
    assert 'scope="col"><a href="#pencils">Pencils' in preview
    assert 'scope="col"><a href="#face">Face' in preview
    for facet in ("Maker", "Region", "Era", "Medium", "Source form", "Interface task"):
        assert f"<dt>{facet}</dt>" in preview


def test_publication_rejects_a_direct_media_link_added_to_shared_prose(tmp_path):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "knowledge/aesthetics").mkdir(parents=True)
    (tmp_path / "docs").mkdir()
    copy(ROOT / "LICENSE", tmp_path / "LICENSE")
    copy(ROOT / "scripts/render_risograph_preview.py", tmp_path / "scripts")
    copytree(ROOT / "docs/wiki-preview", tmp_path / "docs/wiki-preview")
    copytree(ROOT / "knowledge/aesthetics/risograph", tmp_path / "knowledge/aesthetics/risograph")
    profile_path = tmp_path / "knowledge/aesthetics/risograph.md"
    profile = (ROOT / "knowledge/aesthetics/risograph.md").read_text(encoding="utf-8")
    media_url = re.search(r"\[Inspected photograph\]\(([^)]+)\)", profile)[1]
    profile_path.write_text(profile.replace(
        "[Pencils](#pencils)", f"[Pencils]({media_url})", 1,
    ), encoding="utf-8")

    destination = tmp_path / "risograph.html"
    result = subprocess.run(
        [sys.executable, str(tmp_path / "scripts/render_risograph_preview.py"), str(destination)],
        capture_output=True,
        text=True,
        cwd=tmp_path,
    )
    assert result.returncode != 0
    assert "Raw research media cannot be published" in result.stderr
    assert not destination.exists()


def test_copyable_authoring_edition_builds_a_portable_publication(tmp_path):
    example = ROOT / "docs/examples/risograph-authoring"
    destination = tmp_path / "authoring-preview.html"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/render_risograph_preview.py"), str(destination),
         "--profile", str(example / "profile/risograph.md"),
         "--edition", str(example / "publication-preview.json")],
        check=True,
        cwd=tmp_path,
    )

    preview = destination.read_text(encoding="utf-8")
    page = Page(preview)
    rabbit = work(preview, "rabbit-duck-turtle")
    assert "hato-product-7660136136774" in rabbit
    assert "hato-7660136136774-1" in rabbit and "hato-7660136136774-2" in rabbit
    assert "spread near the gutter" in rabbit
    assert not Page(rabbit).tags("img")
    assert not any("download" in a for a in Page(rabbit).tags("a"))
    assert "cdn.shopify.com" not in preview
    assert "#claim-riso-glyph-junction" in [a["href"] for a in page.tags("a")]
    assert "Proposed · <code>riso-tool-rack-proof</code>" in preview
    assert "Display cleared" in work(preview, "inside-of-risograph")
    proof = Page(work(preview, "rack-proof"))
    assert proof.tags("img")[0]["alt"].startswith("Three views of a tool return marker")
    assert any(a.get("download") == "rack-proof.png" for a in proof.tags("a"))
    ids = [attrs["id"] for _, attrs in page.elements if "id" in attrs]
    assert len(set(ids)) == len(ids)
    assert all(a["href"][1:] in ids for a in page.tags("a") if a["href"].startswith("#"))
