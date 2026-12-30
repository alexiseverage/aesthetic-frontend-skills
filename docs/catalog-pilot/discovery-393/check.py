"""Check two isolated, installed Literacy exports for the #393 trial."""

import json
import re
import sys
from pathlib import Path


def read(project, candidate):
    refs = Path(project) / ".agents/skills/aesthetic-literacy/references"
    manifest = json.loads((refs / "aesthetic-manifest.json").read_text())
    rows = (refs / "aesthetic-index.md").read_text().splitlines()
    entries = [e for e in manifest["entries"] if e["status"] == "canonical"]

    def select(source=None, task=None, family=None):
        return [
            e["slug"] for e in entries
            if (not source or source in e.get("sourceForms", []))
            and (not task or task in e.get("interfaceTasks", []))
            and (not family or family == e["family"])
        ]

    assert len(select()) == 498 and "bauhaus" in select()
    assert len(manifest["entries"]) == 501
    assert select("Software interface", "Organize a collection") == []
    assert select("Printed publication", "Organize a collection") == []
    assert select("Software interface", "Compare values") == ["logic-waveform-viewers"]
    assert select("Software interface", "Compare values", "digital-internet-native") == []
    assert select("Software interface", "Invite sign-up") == ["web-2-gloss"]

    changes = [
        ("Printed publication", "sourceForms", "nps-unigrid", 3),
        ("Software interface", "sourceForms", "commander-style-file-managers", 5),
        ("Organize a collection", "interfaceTasks", "christmas-wish-book-catalogs", 4),
    ]
    for term, field, slug, count in changes:
        choices = select(source=term) if field == "sourceForms" else select(task=term)
        assert len(choices) == count + candidate and (slug in choices) == candidate
        row, = [line for line in rows if line.startswith(f"| {term} |")]
        links = re.findall(r"\[([^]]+)\]\(\.\./aesthetics/([\w-]+)\.md\)", row)
        expected = [(e["label"], e["slug"]) for e in entries if e["slug"] in choices]
        assert links == sorted(expected, key=lambda link: link[0].casefold())
        if candidate:
            entry, = [e for e in entries if e["slug"] == slug]
            assert entry.pop(field) == [term]
        rows.remove(row)
    return manifest, rows


if __name__ == "__main__":
    assert read(sys.argv[1], False) == read(sys.argv[2], True)
    print("Verified row links, counts, intersections and unchanged catalog identities.")
