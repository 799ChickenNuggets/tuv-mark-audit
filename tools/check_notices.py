#!/usr/bin/env python3
"""Check the authority crosswalk. Supply local snapshots to replay historical searches."""
import argparse
import csv
from hashlib import sha256
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
DATA = HERE if (HERE / "warning-views.csv").is_file() else HERE.parent / "data"
CONTROLS = {"Rheinland": ("50679241", "60141248"), "SUD": ("086250", "104715")}


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def norm(text):
    return re.sub("[^A-Z0-9]", "", unescape(text).upper())


class Page(HTMLParser):
    def __init__(self, value):
        super().__init__()
        self.lines, self.scripts, self.table, self.row = [], [], [], None
        self.script = False
        self.feed(value)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.script = True
            self.scripts.append("")
        if tag == "tr":
            self.row = []
        if tag == "td" and self.row is not None:
            self.row.append("")

    def handle_endtag(self, tag):
        if tag == "script":
            self.script = False
        if tag == "tr":
            if self.row:
                self.table.append(self.row)
            self.row = None

    def handle_data(self, text):
        if self.script:
            self.scripts[-1] += text
        else:
            self.lines.append(text)
        if self.row:
            self.row[-1] += text


def extract_units(value, kind):
    """Read entire stored tables, including rows beyond the first visible page."""
    if kind == "indexed_lines":
        lines = json.loads(value)["rows"]
        return [norm(lines[str(i)]) for i in range(len(lines))]
    page = Page(value)
    if kind == "html_table":
        rows = page.table
    else:
        check(kind == "embedded_rows", kind)
        candidates = [s for s in page.scripts if "50679241" in s and "rows" in s]
        check(len(candidates) == 1, "Could not identify embedded table")
        s = candidates[0]
        payload = json.JSONDecoder().raw_decode(s[s.index("["):])[0][1]
        start = payload.rfind('"rows":[[', 0, payload.index("50679241"))
        check(start >= 0, "Missing rows")
        rows = json.JSONDecoder().raw_decode(payload[start+7:])[0]
    return [norm(" ".join(map(str, row))) for row in rows]


def read_csv(name, key):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as src:
        items = list(csv.DictReader(src))
    for row in items:
        check(re.fullmatch(r"[A-Z0-9-]+", row[key]), "Invalid key")
        check(row["issuer"] in CONTROLS, row[key])
        check(re.fullmatch(r"[0-9a-f]{64}", row["sha256"]), row[key])
        check(urlparse(row["url"]).scheme == "https", row[key])
    out = {r[key]: r for r in items}
    check(len(out) == len(items), "Duplicate keys")
    return out


def read_capture(folder, key, row):
    ext = ".json" if row.get("format") == "indexed_lines" else ".html.txt"
    data = (folder / (key + ext)).read_bytes()
    check(sha256(data).hexdigest() == row["sha256"], f"Different file for {key}")
    return data.decode("utf-8", errors="replace")


def audit(folder=None):
    cases = read_csv("authority-notices.csv", "case")
    views = read_csv("warning-views.csv", "view")
    check(set(cases) == set("N1 N2 N3 N4 N5 K1 K2 K3".split()), "Incomplete notice set")
    check(set(views) == set("RH-EN RH-US RH-DE RH-LEGACY RH-CN SUD-DE".split()), "Incomplete views")
    results = {"selected_notices": 5, "comparisons": 3, "snapshots_checked": 0}
    tables = {}
    if folder:
        for key, row in views.items():
            body = read_capture(folder, key, row)
            units = extract_units(body, row["format"])
            check(len(units) == int(row["units"]), key)
            for x in CONTROLS[row["issuer"]]:
                check(any(x in line for line in units), f"{key} missing control {x}")
            tables[key] = units
    counts = {}
    for key, case in cases.items():
        check(urlparse(case["url"]).hostname in {"www.anm.ro", "www.aemps.gob.es"}, key)
        needle = case["probe"]
        check(re.fullmatch(r"[0-9]{6,8}", needle) and needle in norm(case["printed_reference"]), key)
        if not folder:
            continue
        page = Page(read_capture(folder, key, case))
        check(norm(case["printed_reference"]) in norm(" ".join(page.lines)), key)
        hits = {k: sum(needle in line for line in table) for k, table in tables.items()
                if views[k]["issuer"] == case["issuer"]}
        check(hits and not any(hits.values()), f"{key} has a numeric hit or no relevant view")
        counts[key] = hits
    if folder:
        check(any("WUXIOWGELS" in x for x in tables["SUD-DE"]), "K3 contextual match missing")
        results.update(snapshots_checked=len(tables)+len(cases), numeric_hits=counts)
    else:
        results["note"] = "Metadata only. Run tools/check_evidence.py to search the saved warning rows."
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshots", type=Path, help="directory of byte-identical local captures")
    print(json.dumps(audit(parser.parse_args().snapshots), indent=2, ensure_ascii=False))
