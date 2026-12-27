#!/usr/bin/env python3
"""Compare transcribed certificate fields locally. Blank means unknown, never equal."""
import argparse
import csv
import json
from pathlib import Path
from collections import defaultdict

DATA = Path(__file__).resolve().parents[1] / "data"
COLUMNS = "case side base version report issued technical holder scope".split()
SIDES = {"display", "comparison", "register"}


def same(a, b, field):
    return bool(a[field] and b[field] and a[field] == b[field])


def changed(a, b, field):
    return bool(a[field] and b[field] and a[field] != b[field])


def compare(rows):
    if set(rows) != SIDES:
        raise ValueError(f"Expected {sorted(SIDES)}")
    a, b, ref = (rows[k] for k in ("display", "comparison", "register"))
    key = same(a, b, "base") and same(a, b, "version")
    diff = [k for k in ("holder", "scope") if changed(a, b, k)]
    details = same(a, b, "issued") and same(a, b, "technical")
    backing = all(same(b, ref, k) for k in ("base", "holder", "scope", "issued"))
    if any(changed(b, ref, k) for k in ("version", "report", "technical")):
        backing = False
    signals = {
        "different_copy": bool(key and diff),
        "same_report": same(a, b, "report"),
        "same_details": details,
        "record_backs_copy": backing,
    }
    # Reversed or missing comparators need a human check. Never infer that an
    # issuer authorised a copy just because the visible register fields agree.
    return dict(same_printed_reference=key, changed_fields=diff, **signals,
                pair_for_review=all(signals.values()))


def audit(path=DATA / "pairs.csv"):
    groups = defaultdict(dict)
    with path.open(newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src)
        if reader.fieldnames != COLUMNS:
            raise ValueError(f"Expected {COLUMNS}")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError("Malformed row")
            row = {k: v.strip() for k, v in row.items()}
            case, side = row["case"], row["side"]
            if not case or side not in SIDES or side in groups[case]:
                raise ValueError("Blank group, unknown side or duplicate entry")
            groups[case][side] = row
    if not groups:
        raise ValueError("No cases")
    return {case: compare(sides) for case, sides in groups.items()}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path, nargs="?", default=DATA / "pairs.csv")
    print(json.dumps(audit(cli.parse_args().input), indent=2))
