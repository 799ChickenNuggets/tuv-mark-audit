#!/usr/bin/env python3
"""Recount the de-identified follow-up. No URL, OCR, registry or authenticity checks."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def rows(path, fields):
    with path.open(newline="", encoding="utf-8-sig") as src:
        items = csv.DictReader(src)
        require(items.fieldnames == fields.split(), f"Unexpected fields in {path.name}")
        for row in items:
            require(None not in row and None not in row.values(), f"Bad row {items.line_num}")
            yield row


def tokens(value):
    items = value.split()
    require(" ".join(sorted(set(items))) == value, "Use sorted distinct document codes")
    return set(items)


def recount(folder=DATA):
    profile, groups, exact = {}, set(), set()
    for doc in rows(folder / "followup-documents.csv", "document profile number_group prefix_match"):
        key, group = doc["document"], doc["number_group"]
        require(key not in profile and re.fullmatch(r"[AB][1-9]", key), "Bad document code")
        require(re.fullmatch(r"G[1-4]", doc["profile"]), "Bad profile")
        require(re.fullmatch(r"K[0-9]{2}", group), "Bad number group")
        same = key.startswith("A")
        require(doc["prefix_match"] == ("same" if same else "different"), "Inconsistent prefix")
        profile[key] = doc["profile"]
        groups.add(group)
        if same:
            exact.add(key)

    totals, by_image, by_text, by_profile = Counter(), Counter(), Counter(), Counter()
    seen = set()
    for row in rows(folder / "followup-pages.csv", "profile images repeated_in_text pages"):
        name = row["profile"]
        linked, printed = tokens(row["images"]), tokens(row["repeated_in_text"])
        pattern = (name, row["images"], row["repeated_in_text"])
        require(pattern not in seen, "Duplicate pattern")
        seen.add(pattern)
        require(name in profile.values(), "Unknown profile")
        require(all(profile.get(k) == name for k in linked), "Document outside profile")
        require(printed <= linked, "Text document absent from the image set")
        require(re.fullmatch(r"[1-9][0-9]*", row["pages"]), "Expected a positive page count")
        n = int(row["pages"])
        by_profile[name] += n
        by_image.update(dict.fromkeys(linked, n))
        by_text.update(dict.fromkeys(printed, n))
        # Count a URL once, even when it contains two priority images.
        hits = linked & exact
        totals["pages"] += n
        totals["any_reviewed_image"] += n * bool(linked)
        totals["same_base_conflict"] += n * bool(hits)
        totals["multiple_same_base_conflicts"] += n * (len(hits) > 1)
        totals["different_prefix_only"] += n * bool(linked and not hits)
        totals["none_of_the_reviewed_images"] += n * (not linked)

    require(set(by_image) == set(profile) and profile, "Missing document coverage")
    return dict(documents=len(profile), number_groups=len(groups), same_prefix_documents=len(exact),
                **totals, image_links=sum(by_image.values()), links_with_full_text=sum(by_text.values()),
                pages_per_profile=dict(by_profile), pages_per_document=dict(by_image),
                full_text_pages_per_document=dict(by_text))


if __name__ == "__main__":
    print(json.dumps(recount(), sort_keys=True, indent=2))
