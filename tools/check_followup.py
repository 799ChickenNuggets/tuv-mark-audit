#!/usr/bin/env python3
"""Recount the coded marketplace observations without loading websites or images."""
import argparse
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


def summary(counts):
    """Keep page totals distinct from image appearances, including multi-image pages."""
    per_image = counts["pages_per_document"]
    pages = counts["same_base_conflict"]
    appearances = sum(value for key, value in per_image.items() if key.startswith("A"))
    return "\n".join((
        f'{counts["pages"]} selected pages across {len(counts["pages_per_profile"])} profiles',
        f'{counts["same_prefix_documents"]} scans with conflicting records on {pages} distinct pages',
        f'  {appearances} appearances - {appearances - pages} repeat appearances = {pages} pages',
        f'  {counts["multiple_same_base_conflicts"]} pages link more than one of those scans',
        f'{counts["different_prefix_only"]} pages link only scans with different prefixes',
        f'{counts["none_of_the_reviewed_images"]} pages link none of the reviewed scans',
        "Counts describe image links. They cannot establish forgery or seller intent.",
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", action="store_true", help="print a short summary instead of JSON")
    args = parser.parse_args()
    counts = recount()
    print(summary(counts) if args.summary else json.dumps(counts, sort_keys=True, indent=2))
