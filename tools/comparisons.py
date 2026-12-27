#!/usr/bin/env python3
"""Build a reader's index of authority-described comparisons and compare expiry dates."""
from argparse import ArgumentParser
from collections import Counter
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "COMPARISONS.md"


def comparisons():
    with (ROOT / "data" / "historical-references.csv").open(newline="", encoding="utf-8-sig") as src:
        return [r for r in csv.DictReader(src) if r["comparison"] == "same_number"]


def expiry(r):
    a, b = r["original_expiry"], r["copy_expiry"]
    if not a or not b:
        return "missing"
    left, right = map(date.fromisoformat, (a, b))
    return "same" if left == right else "later" if right > left else "earlier"


def build():
    rows = comparisons()
    groups = Counter(map(expiry, rows))
    lines = [
        "# Genuine numbers on disputed copies",
        "",
        f"Authorities linked **{len(rows)} disputed references** to actual credentials in this historical "
        "set. Each case link leads to the authority notice. The number can also appear on a legitimate copy.",
        "",
        f"Where both expiry dates were available, **{groups['later']} copies expired later**, "
        f"{groups['same']} kept the same expiry and {groups['earlier']} expired earlier. "
        f"In {groups['missing']} groups a date was missing. The comparison uses the dates in the main "
        "notice table. It says nothing about current market status or any later extension.",
        "",
        "An empty comparison is shown as a dash. The copy may also differ in ways beyond the field shown. "
        "The original can be identified at a broader level than the full printed version. "
        "See [grouping and limitations](HISTORY.md) and [the underlying observations](../data/historical-references.csv).",
        "",
        "| Notice | Disputed reference | Product in the notice | What differs | Original expiry → copy expiry |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        def clean(field):
            return row[field].replace("|", r"\|")
        years = "—" if expiry(row) == "missing" else row["original_expiry"] + " → " + row["copy_expiry"]
        lines.append(f"| [{row['family_id']}]({row['url']}) | `{clean('reference')}` | "
                     f"{clean('product')} | {clean('changed_or_distinguishing_fields')} | {years} |")
    lines += ["", "[Worked examples](HISTORY.md) · [Earlier notices](AUTHORITY-NOTICES.md) · [Results](../README.md)"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="compare the generated index with the published one")
    if cli.parse_args().check:
        if INDEX.read_text(encoding="utf-8") != build():
            raise SystemExit("Index differs from source table")
        print("Comparison index matches the entries and dates.")
    else:
        print(build(), end="")
