#!/usr/bin/env python3
"""Build a self-contained reading preview from the shared Risograph research."""

import argparse
import hashlib
import json
import re
from base64 import b64encode
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "knowledge/aesthetics/risograph.md"
RECORDS = PROFILE.with_suffix("")
PREVIEW = ROOT / "docs/wiki-preview"
EDITION = RECORDS / "publication-preview.json"
LEDGER = RECORDS / "media-ledger.json"
REPOSITORY = "https://github.com/alexiseverage/aesthetic-frontend-skills"
RIGHTS_LABELS = {
    "link-only": "Link only · rights unconfirmed",
    "display-cleared": "Display cleared",
    "original": "Original diagram",
}
FACETS = ("maker", "region", "era", "medium", "source form", "interface task")
IMAGE_TYPES = {".jpg": "image/jpeg", ".png": "image/png"}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def link(url, label):
    target = urlsplit(url)
    if not url.startswith("#") and not (target.scheme == "https" and target.hostname):
        raise ValueError(f"Expected a document anchor or HTTPS link, got {url!r}")
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def inline_markdown(value):
    """Render the inline notation used by the selected research sections."""
    token = r"(\[([^\]]+)\]\(([^)]+)\))|(`([^`]+)`)|(\*([^*]+)\*)"
    chunks = []
    cursor = 0
    for match in re.finditer(token, value):
        chunks.append(escape(value[cursor:match.start()]))
        if match[1]:
            chunks.append(link(match[3], match[2]))
        elif match[4]:
            chunks.append(f"<code>{escape(match[5])}</code>")
        else:
            chunks.append(f"<em>{escape(match[7])}</em>")
        cursor = match.end()
    chunks.append(escape(value[cursor:]))
    return "".join(chunks)


def profile_section(profile, heading, depth=2):
    prefix = "#" * depth
    match = re.search(
        rf"^{prefix} {heading}\n(.*?)(?=^#{{1,{depth}}} |\Z)", profile, re.M | re.S
    )
    if not match:
        raise ValueError(f"Missing research section: {heading}")
    return match


def time_tag(value):
    time = date.fromisoformat(value)
    return f'<time datetime="{time.isoformat()}">{time:%d %b %Y}</time>'


def render_synthesis(profile):
    section = profile_section(profile, r"Current Synthesis — (\d{4}-\d{2}-\d{2})")
    paragraphs = "\n".join(f"<p>{inline_markdown(line)}</p>" for line in section[2].strip().split("\n\n"))
    return f'<p class="edition">Research updated {time_tag(section[1])}</p>\n{paragraphs}'


def render_claims(profile, diagrams):
    rows = profile_section(profile, "Claims", depth=3)[1].strip().splitlines()[2:]
    claims = []
    for row in rows:
        identity, claim, limit = (cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", row.strip("|")))
        claim_id, basis = identity.split(" · ", 1)
        claim_id = claim_id.strip("`")
        illustration = (
            f'<p>{link(diagrams[claim_id], "Open the original diagram")}</p>'
            if claim_id in diagrams else ""
        )
        claims.append(f"""
<li id="claim-{escape(claim_id)}">
  <p class="edition">{escape(basis)} · <code>{escape(claim_id)}</code></p>
  <p>{inline_markdown(claim)}</p>
  <p class="limit">{inline_markdown(limit)}</p>
  {illustration}
</li>""")
    return "\n".join(claims)


def render_research_updates(profile):
    updates = profile_section(profile, "Research Updates")[1].strip().splitlines()
    entries = []
    for update in reversed(updates):
        day, note = update.removeprefix("- ").split(": ", 1)
        entries.append(f"<li>{time_tag(day)} <p>{inline_markdown(note)}</p></li>")
    return "\n".join(entries)


def asset_data(item, assets_directory):
    """Resolve local bytes only for a view with an explicit display decision."""
    status = item["rights"]["status"]
    if status == "link-only":
        return None
    if status not in ("display-cleared", "original"):
        raise ValueError(f"{item['id']}: unknown publication status {status!r}")
    rights = item["rights"]
    if not all(rights.get(key) for key in ("checked_on", "terms", "license_url", "license_name")):
        raise ValueError(f"{item['id']}: missing display permission terms")

    asset = item["asset"]
    filename = Path(asset["filename"])
    if filename.name != str(filename) or filename.suffix not in IMAGE_TYPES:
        raise ValueError(f"{item['id']}: expected a local JPEG or PNG asset")
    asset_path = assets_directory / filename
    if not asset_path.is_file():
        asset_path = PREVIEW / filename
    payload = asset_path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != asset["sha256"]:
        raise ValueError(f"{item['id']}: asset digest differs from the reviewed copy")
    return f"data:{IMAGE_TYPES[filename.suffix]};base64,{b64encode(payload).decode('ascii')}"


def render_figure(item, uri):
    asset = item["asset"]
    labels = ""
    if item.get("figure_labels"):
        items = "".join(f"<li>{escape(label)}</li>" for label in item["figure_labels"])
        labels = f'<ol class="separations">{items}</ol>'
    return f"""
<figure>
  <img src="{uri}" alt="{escape(asset['alt'])}"
       width="{int(asset['width'])}" height="{int(asset['height'])}">
  {labels}
  <figcaption>{escape(item['caption'])}</figcaption>
</figure>"""


def render_work(item, inspected_views, source, assets_directory):
    title = escape(item["title"])
    rights = item["rights"]
    status = rights["status"]
    uri = asset_data(item, assets_directory)
    artwork = render_figure(item, uri) if uri else f'<p class="caption">{escape(item["caption"])}</p>'
    exact_view = ""
    for view, locator in inspected_views:
        dimensions = view["resolution"]
        access = time_tag(view["accessed_at"])
        exact_view += f"""
  <dt>Work and inspected view</dt>
  <dd><code>{escape(view['artifact_id'])}</code><br><code>{escape(view['record_id'])}</code><br>
    {escape(locator)}. {dimensions['width']} × {dimensions['height']}. Inspected {access}.</dd>"""
    terms = escape(rights["terms"])
    if rights.get("license_url"):
        terms += " " + link(rights["license_url"], rights["license_name"])
    download = ""
    if status == "original":
        filename = escape(item["asset"]["filename"])
        download = f'<p><a href="{uri}" download="{filename}">Download the original diagram</a></p>'
    return f"""
<article id="{escape(item['id'])}" class="work {status}">
  <header>
    <h3>{title}</h3>
    <span class="permission">{RIGHTS_LABELS[status]}</span>
  </header>
  {artwork}
  <dl class="metadata">
    <dt>Work credit</dt><dd>{escape(item['work_credit'])}</dd>
    <dt>Reproduction credit</dt><dd>{escape(item['reproduction_credit'])}</dd>
    <dt>Date</dt><dd>{escape(item['date'])}</dd>
    {exact_view}
    <dt>Terms and permission</dt><dd>{terms} Checked {time_tag(rights['checked_on'])}.</dd>
    <dt>Production reuse</dt><dd>{escape(rights['production'])}</dd>
  </dl>
  <p>{link(source, "Publisher or provenance record for " + item["title"])}</p>
  {download}
</article>"""


def render_facets(works):
    terms = []
    for facet in FACETS:
        groups = {}
        for work in works:
            value = work["facets"].get(facet)
            if value:
                groups.setdefault(value, []).append(link("#" + work["id"], work["title"]))
        items = "".join(
            f"<li>{escape(value)}<span>{', '.join(works)}</span></li>"
            for value, works in sorted(groups.items())
        )
        terms.append(f'<div><dt>{escape(facet.capitalize())}</dt><dd><ul>{items}</ul></dd></div>')
    return "\n".join(terms)


def render_comparison(comparison, works_by_id):
    columns = "".join(
        f'<th scope="col">{link("#" + work_id, works_by_id[work_id]["title"])}</th>'
        for work_id in comparison["works"]
    )
    rows = []
    for label, *values in comparison["rows"]:
        if len(values) != len(comparison["works"]):
            raise ValueError(f"Comparison row {label!r} needs one value per work")
        cells = "".join(f"<td>{escape(value)}</td>" for value in values)
        rows.append(f'<tr><th scope="row">{escape(label)}</th>{cells}</tr>')
    return f"""
<table>
  <caption>{escape(comparison["caption"])}</caption>
  <thead><tr><th scope="col">Detail</th>{columns}</tr></thead>
  <tbody>{"".join(rows)}</tbody>
</table>"""


def render(profile_path=PROFILE, edition_path=EDITION):
    profile = profile_path.read_text(encoding="utf-8")
    edition = load_json(edition_path)
    if edition["version"] != 1:
        raise ValueError("Unsupported Risograph publication record version")
    ledger = load_json(LEDGER)
    by_view = {view["record_id"]: view for view in ledger["media"]}
    works = edition["works"]
    inspected = {
        work["id"]: [(by_view[view["id"]], view["locator"]) for view in work.get("views", [])]
        for work in works
    }
    sources = {
        work["id"]: inspected[work["id"]][0][0]["source_url"] if inspected[work["id"]] else work["source"]
        for work in works
    }
    articles = "\n".join(
        render_work(work, inspected[work["id"]], sources[work["id"]], edition_path.parent)
        for work in works
    )
    diagrams = {
        work["source"].removeprefix("#claim-"): "#" + work["id"]
        for work in works if work["rights"]["status"] == "original" and work["source"].startswith("#claim-")
    }
    bibliography = "\n".join(
        f'<li id="source-{entry["id"]}">'
        f'{link(sources[entry["work"]] if "work" in entry else entry["url"], entry["label"])}'
        f'<p>{escape(entry["note"])}</p></li>'
        for entry in edition["bibliography"]
    )
    history = "\n".join(
        f'<li><strong>{escape(event["date"])}</strong><p>{escape(event["text"])} '
        f'{link("#source-" + event["source"], "Source")}</p></li>'
        for event in edition["history"]
    )
    correction = urlencode({
        "title": "Risograph research correction",
        "body": "Work, view or claim ID:\n\nSuggested correction:\n\nSource and location in the source:\n",
    })
    content = {
        "title": escape(edition["title"]),
        "lead": escape(edition["lead"]),
        "synthesis": render_synthesis(profile),
        "trace": link("#claim-" + edition["trace_claim"], edition["trace_label"]),
        "claims": render_claims(profile, diagrams),
        "works": articles,
        "context_intro": inline_markdown(edition["context"][0]),
        "context_detail": inline_markdown(edition["context"][1]),
        "history": history,
        "comparison": render_comparison(edition["comparison"], {work["id"]: work for work in works}),
        "related": inline_markdown(edition["related"]),
        "facets": render_facets(works),
        "bibliography": bibliography,
        "research_updates": render_research_updates(profile),
        "reviewed_on": time_tag(edition["reviewed_on"]),
        "editorial_credit": escape(edition["editorial_credit"]),
        "correction_link": link(f"{REPOSITORY}/issues/new?{correction}", "Open a sourced correction"),
        "license_text": escape((ROOT / "LICENSE").read_text(encoding="utf-8").strip()),
    }
    template = Template((PREVIEW / "risograph.html.in").read_text(encoding="utf-8"))
    document = template.substitute(content)
    for view in ledger["media"]:
        media_url = view.get("media_url")
        if media_url and escape(media_url.split("?", 1)[0]) in document:
            raise ValueError(f"Raw research media cannot be published: {view['record_id']}")
    return document


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination HTML file")
    parser.add_argument("--profile", type=Path, default=PROFILE, help="Research profile to read")
    parser.add_argument("--edition", type=Path, default=EDITION, help="Publication record to read")
    args = parser.parse_args()
    args.output.write_text(render(args.profile, args.edition), encoding="utf-8")


if __name__ == "__main__":
    main()
