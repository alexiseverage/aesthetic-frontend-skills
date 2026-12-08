#!/usr/bin/env python3
"""Audit an AFS media ledger. No network, writes, or third-party dependencies."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

FULL = {"full-size", "complete-original", "timed-playback", "interactive", "full-artifact"}
INSPECTIONS = FULL | {"thumbnail", "unavailable", "uninspected"}
TYPES = {"still", "video", "website", "artifact"}
DIMENSIONS = {"palette", "type", "texture", "shape", "motion", "spatial", "cultural-markers"}


def pdf_page(parts, media_mime):
    if parts.path.lower().endswith(".pdf") or media_mime == "application/pdf":
        for key, value in parse_qsl(parts.fragment):
            if key.lower() == "page" and re.fullmatch(r"[0-9]+", value) and value.lstrip("0"):
                return "page=" + value.lstrip("0")
    return ""


def normalized_media_url(value, media_mime):
    parts = urlsplit(value)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in {"fbclid", "gclid"}]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path, urlencode(sorted(query)), pdf_page(parts, media_mime)))


def audit(data, minimum=10, target=None):
    records = data.get("media") if isinstance(data, dict) else None
    if not isinstance(records, list):
        raise ValueError("Root must be an object with a media array")
    target = max(30, minimum) if target is None else target
    if minimum < 1 or target < minimum:
        raise ValueError("Require positive minimum and target >= minimum")
    errors, exclusions, by_id = [], [], {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f"Record {index} must be an object")
            continue
        identity = record.get("record_id")
        if not isinstance(identity, str) or not identity.strip() or identity in by_id:
            errors.append(f"Record {index} needs a unique nonempty record_id")
            continue
        by_id[identity] = record
        previous_errors = len(errors)
        if not isinstance(record.get("artifact_id"), str) or not record["artifact_id"].strip():
            errors.append(f"{identity}: missing artifact_id")
        if not isinstance(record.get("media_type"), str) or record["media_type"] not in TYPES or not isinstance(record.get("inspection"), str) or record["inspection"] not in INSPECTIONS:
            errors.append(f"{identity}: invalid media_type or inspection")
        if not isinstance(record.get("review_status"), str) or record["review_status"] not in {"original", "duplicate", "unresolved"}:
            errors.append(f"{identity}: invalid review_status")
        for field in ("media_mime", "media_item"):
            if field in record and (not isinstance(record[field], str) or not record[field].strip()):
                errors.append(f"{identity}: {field} must be a nonempty string")
        sha = record.get("sha256")
        if sha is not None and (not isinstance(sha, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", sha)):
            errors.append(f"{identity}: sha256 must be a real 64-character hexadecimal digest")
        for flag in ("generated", "downloaded", "qualifying_example", "source_verified", "detail_legible"):
            if flag in record and not isinstance(record[flag], bool):
                errors.append(f"{identity}: {flag} must be a boolean")
        if len(errors) > previous_errors:
            del by_id[identity]

    parent = {identity: identity for identity in by_id}

    def find(identity):
        while parent[identity] != identity:
            parent[identity] = parent[parent[identity]]
            identity = parent[identity]
        return identity

    def union(left, right):
        parent[find(right)] = find(left)

    keys = {}
    for identity, record in by_id.items():
        if record.get("generated") is True:
            continue
        identities = [("artifact", record.get("artifact_id"))]
        item = record.get("media_item", "").strip().casefold()
        page = ""
        if isinstance(record.get("media_url"), str) and record["media_url"]:
            try:
                media_url = normalized_media_url(record["media_url"], record.get("media_mime", "").strip().lower())
                identities.append(("url", media_url, item))
                page = urlsplit(media_url).fragment
            except ValueError:
                errors.append(f"{identity}: malformed media_url")
        if isinstance(record.get("sha256"), str):
            identities.append(("hash", record["sha256"].lower(), page, item))
        for key in identities:
            if key in keys:
                union(identity, keys[key])
            keys[key] = identity
        original = record.get("duplicate_of")
        if record.get("review_status") == "duplicate":
            original_record = by_id.get(original) if isinstance(original, str) else None
            if (
                original == identity
                or original_record is None
                or original_record.get("review_status") != "original"
                or original_record.get("generated") is True
            ):
                errors.append(f"{identity}: duplicate_of must refer to an original, nongenerated record")
            else:
                union(identity, original)
        elif original is not None:
            errors.append(f"{identity}: duplicate_of requires duplicate review_status")

    eligible = {}
    for identity, record in by_id.items():
        reasons = []
        if record.get("generated") is True:
            reasons.append("generated application asset")
        if record.get("qualifying_example") is False:
            reasons.append("boundary/counterexample")
        if record.get("inspection") not in FULL:
            reasons.append("not a full-media inspection")
        if record.get("review_status") != "original":
            reasons.append("duplicate or unresolved identity")
        if record.get("source_verified") is not True or record.get("detail_legible") is not True:
            reasons.append("unverified provenance or inadequate detail")
        required = ("source_url", "media_url", "title", "creator", "accessed_at", "handling")
        if any(not isinstance(record.get(field), str) or not record[field].strip() for field in required):
            reasons.append("incomplete source/handling metadata")
        try:
            date.fromisoformat(record.get("accessed_at", ""))
        except (TypeError, ValueError):
            reasons.append("invalid access date")
        for field in ("source_url", "media_url"):
            value = record.get(field)
            try:
                parts = urlsplit(value) if isinstance(value, str) else None
                valid_url = parts is not None and parts.scheme in {"https", "http"} and bool(parts.netloc)
            except ValueError:
                valid_url = False
            if not valid_url:
                reasons.append(f"invalid {field}")
        observations = record.get("observations")
        if not isinstance(observations, list) or not observations or any(
            not isinstance(item, dict) or not isinstance(item.get("observation"), str) or not item["observation"].strip()
            or not isinstance(item.get("dimensions"), list) or not item["dimensions"]
            or any(not isinstance(dimension, str) or dimension not in DIMENSIONS for dimension in item["dimensions"])
            for item in observations
        ):
            reasons.append("missing substantive dimension observations")
        if record.get("media_type") == "video" and (record.get("inspection") != "timed-playback" or not isinstance(record.get("timestamps"), list) or not record["timestamps"] or any(not isinstance(value, str) or not value.strip() for value in record["timestamps"])):
            reasons.append("video requires actual playback intervals")
        if record.get("media_type") == "website" and (record.get("inspection") != "interactive" or not isinstance(record.get("states"), list) or not record["states"] or any(not isinstance(value, str) or not value.strip() for value in record["states"])):
            reasons.append("website requires inspected interactive states")
        if record.get("media_type") == "still" and record.get("inspection") not in {"full-size", "complete-original"}:
            reasons.append("still requires full-size or verified complete-original inspection")
        if reasons:
            exclusions.append({"record_id": identity, "reasons": reasons})
        else:
            eligible.setdefault(find(identity), []).append(record)

    groups = {}
    for identity, record in by_id.items():
        if record.get("generated") is not True:
            groups.setdefault(find(identity), []).append(identity)
    representatives = [group[0] for group in eligible.values()]
    coverage = {dimension: [] for dimension in sorted(DIMENSIONS)}
    for group in eligible.values():
        for dimension in DIMENSIONS:
            if any(dimension in observation["dimensions"] for record in group for observation in record["observations"]):
                coverage[dimension].append(group[0]["artifact_id"])
    count = len(representatives)
    return {
        "records": len(records),
        "thumbnail_records": sum(record.get("inspection") == "thumbnail" for record in by_id.values()),
        "full_media_records": sum(record.get("inspection") in FULL and record.get("generated") is not True for record in by_id.values()),
        "unresolved_records": sum(record.get("review_status") == "unresolved" for record in by_id.values()),
        "generated_assets": sum(record.get("generated") is True for record in by_id.values()),
        "downloaded_reference_files": sum(record.get("downloaded") is True and record.get("generated") is not True for record in by_id.values()),
        "duplicate_groups": [identities for identities in groups.values() if len(identities) > 1],
        "duplicate_versions": sum(len(identities) - 1 for identities in groups.values()),
        "qualifying_unique_artifacts": count,
        "modalities": dict(Counter(record["media_type"] for record in representatives)),
        "source_domains": dict(Counter(urlsplit(record["source_url"]).netloc.lower() for record in representatives)),
        "dimension_support": coverage,
        "minimum": minimum, "target": target,
        "floor_met": count >= minimum and not errors,
        "target_met": count >= target and not errors,
        "errors": errors, "excluded_records": exclusions,
        "confidence": "Requires human claim, diversity, and visual-inspection review; count alone does not establish confidence",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--minimum", type=int, default=10)
    parser.add_argument("--target", type=int, help="Defaults to 30 or the minimum, whichever is higher")
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.ledger.read_text()), args.minimum, args.target)
    except (ValueError, OSError) as error:
        parser.exit(2, f"Media audit failed: {error}\n")
    print(json.dumps(result, indent=2))
    return 0 if result["floor_met"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
