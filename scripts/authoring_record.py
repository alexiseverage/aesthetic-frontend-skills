"""Validate the machine-checkable parts of the versioned Markdown work record."""

import re


KEY = r"[a-z0-9]+(?:-[a-z0-9]+)*"
WORK_ID = re.compile(rf"^- \*\*Work ID:\*\* `({KEY})`\. \S", re.M)
VIEW = re.compile(rf"^- \*\*Inspected view:\*\* `({KEY})` · (Still|Playable|Interactive|Source text)\. \S", re.M)
CLAIM_ID = re.compile(rf"`({KEY})` · (Observed|Measured|Documented|Inferred|Proposed)(?: · (Timed|Prevalence))?")
CLAIM_HEADER = "| ID and basis | Claim, source and scope | Confidence and limit |"
CLAIM_SEPARATOR = "|---|---|---|"


def work_record_errors(record: str) -> list[str]:
    sections = re.split(r"^### (.+)$", record, flags=re.M)
    headings = sections[1::2]
    if len(headings) < 2 or headings[-1] != "Claims" or headings.count("Claims") != 1:
        return ["Work and Claim Record (v1) needs a work subsection followed by a Claims subsection"]

    errors: list[str] = []
    work_ids: set[str] = set()
    view_types: dict[str, str] = {}
    for heading, content in zip(headings[:-1], sections[2:-1:2]):
        ids = WORK_ID.findall(content)
        if len(ids) != 1:
            errors.append(f"{heading}: provide one Work ID and its attribution")
        elif ids[0] in work_ids:
            errors.append(f"{heading}: duplicate Work ID {ids[0]!r}")
        else:
            work_ids.add(ids[0])

        views = VIEW.findall(content)
        if not views or len(views) != content.count("- **Inspected view:**"):
            errors.append(f"{heading}: identify each inspected view and its type (Still, Playable, Interactive or Source text)")
        for view_id, view_type in views:
            if view_id in view_types:
                errors.append(f"{heading}: duplicate inspected view {view_id!r}")
            view_types[view_id] = view_type

        if not re.search(r"^- \*\*Handling:\*\* \S", content, flags=re.M):
            errors.append(f"{heading}: record a Handling decision for the work and reproduction")

    errors.extend(claim_errors(sections[-1], view_types))
    return errors


def claim_errors(section: str, view_types: dict[str, str]) -> list[str]:
    rows = section.strip().splitlines()
    if len(rows) < 3 or rows[:2] != [CLAIM_HEADER, CLAIM_SEPARATOR]:
        return ["Use the version 1 Claims table with at least one claim"]

    errors: list[str] = []
    seen: set[str] = set()
    for row in rows[2:]:
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
        identity = CLAIM_ID.fullmatch(cells[0])
        if len(cells) != 3 or not all(cells) or not identity:
            errors.append(f"Each claim needs an ID, one basis, scoped evidence and a confidence or limit: {row}")
            continue
        claim_id, basis, kind = identity.groups()
        if claim_id in seen:
            errors.append(f"Duplicate claim ID {claim_id!r}")
        seen.add(claim_id)

        claim = cells[1]
        views = re.findall(rf"`({KEY})`", claim)
        if basis != "Proposed" and not views:
            errors.append(f"{claim_id}: cite an inspected view ID in the claim")
        for view_id in views:
            if view_id not in view_types:
                errors.append(f"{claim_id}: unknown inspected view {view_id!r}")
        if kind == "Timed" and basis != "Proposed":
            if not any(view_types.get(view_id) in ("Playable", "Interactive") for view_id in views):
                errors.append(f"{claim_id}: Timed claims require a Playable or Interactive view")
        if kind == "Prevalence":
            match = re.search(r"\b(\d+)/(\d+) in (?:the )?\S", claim)
            if not match or not 0 <= int(match[1]) <= int(match[2]) or int(match[2]) == 0:
                errors.append(f"{claim_id}: Prevalence requires a numerator/denominator and a named sample")
    return errors
