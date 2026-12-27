#!/usr/bin/env python3
"""Check historical authority reference groups. No network calls."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import date, datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
DATA = HERE if (HERE / "historical-references.csv").is_file() else HERE.parent / "data"
HOSTS = {"ANMDMR": {"www.anm.ro"}, "AEMPS": {"www.aemps.gob.es"},
         "CAIB": {"www.caib.es", "apps.caib.es"}, "La Rioja": {"www.riojasalud.es"}}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        items = list(csv.DictReader(src))
    check(items and all(None not in r and None not in r.values() for r in items), path)
    return items


def number_key(value):
    text = re.sub(r"^(0123|O123|0197)/+\s*", "", value.strip())
    text = re.sub("[^A-Z0-9]", "", text.upper())
    return re.sub("REV[0-9]*$", "", text)


def numeric_probe(row):
    ref = re.sub(r"^(0123|O123|0197)/+\s*", "", row["reference"])
    if row["issuer"] == "Rheinland":
        return re.search("[0-9]{7,9}", ref).group()
    if ref.startswith("S 951"):
        return "951114754"
    return re.search(r"(?<!\d)\d{5,6}(?!\d)", ref).group()


def stats(rows):
    return dict(references=len(rows), probes=len({(r["issuer"], r["probe"]) for r in rows}),
                issuers=Counter(r["issuer"] for r in rows),
                comparisons=Counter(r["comparison"] for r in rows),
                warning_text=Counter(r["warning_result"] for r in rows))


def verify(data=DATA, snapshots=None, authorities=None, prior=DATA, tools=HERE):
    refs, links, images = [read(data / ("historical-" + f + ".csv"))
                           for f in ("references", "sources", "scans")]
    previous = read(prior / "authority-notices.csv")
    cfg = {r["view"]: r for r in read(prior / "warning-views.csv")}
    check(len(previous) == 8 and {x["case"] for x in previous} ==
          set("N1 N2 N3 N4 N5 K1 K2 K3".split()), "Prior cases")
    check(set(cfg) == set("RH-EN RH-US RH-DE RH-LEGACY RH-CN SUD-DE".split()), "Issuer views")
    known = {x["probe"] for x in previous} | {"50679241"}
    tables = {}
    if snapshots:
        sys.path.insert(0, str(tools.resolve(strict=True)))
        import check_notices as parser
        for key, view in cfg.items():
            raw = parser.read_capture(snapshots, key, view)
            rows = parser.extract_units(raw, view["format"])
            check(len(rows) == int(view["units"]), key)
            for needle in parser.CONTROLS[view["issuer"]]:
                check(any(needle in line for line in rows), (key, needle))
            tables[key] = rows
    groups = {r["family_id"]: r for r in refs}
    check(len(refs) == len(groups) == len({r["number_key"] for r in refs}), "Duplicate group")
    check(set(groups) == {f"H{i:03}" for i in range(1, len(groups) + 1)}, "Group IDs")
    evidence = defaultdict(list)
    digests = {x["sha256"] for x in links}
    check(len({(r["family_id"], r["sha256"]) for r in links}) == len(links), "Duplicate link")
    for item in links:
        key = item["family_id"]
        url, digest = urlparse(item["url"]), item["sha256"]
        check(item["number_key"] == groups[key]["number_key"], key)
        check(url.scheme == "https" and url.hostname in HOSTS[item["authority"]], key)
        check(re.fullmatch(r"[a-f0-9]{64}", digest), key)
        check(item["role"] in {"main", "linked"}, key)
        captured = datetime.fromisoformat(item["captured_utc"])
        check(captured.tzinfo and date.fromisoformat(item["notice_date"]) <= captured.date(), key)
        evidence[key].append(item)
    for key, row in groups.items():
        src = evidence[key]
        main = [x for x in src if x["role"] == "main"]
        check(len(main) == 1 and len(src) == int(row["additional_sources"]) + 1, key)
        check(all(row[k] == v for k, v in main[0].items() if k != "role"), key)
        check(min(x["notice_date"] for x in src) == row["first_notice_in_capture"], key)
        for field in ("copy_issue_or_from", "copy_expiry", "original_issue_or_from", "original_expiry"):
            if row[field]:
                date.fromisoformat(row[field])
        probe, full = row["probe"], row["number_key"]
        check(number_key(row["reference"]) == full and numeric_probe(row) == probe, key)
        check(probe and probe in full and probe not in known, key)
        other = number_key(row["original_reference"])
        if row["comparison"] == "same_number":
            # H056 gives the original as base number only. See the notice and page 3.
            check(other == full or (key == "H056" and other == probe == "60091522"), key)
        elif row["comparison"] == "different_number":
            check(other and other != full, key)
        else:
            check(not other, key)
        chosen = {k for k, v in cfg.items() if v["issuer"] == row["issuer"]}
        full_hits = set(filter(None, row["key_hit_views"].split(",")))
        probe_hits = set(filter(None, row["probe_hit_views"].split(",")))
        check(chosen and full_hits <= probe_hits <= chosen, key)
        result = "key_hit" if full_hits else "fragment_only" if probe_hits else "no_fragment_hit"
        check(row["warning_result"] == result, key)
        if snapshots:
            for needle, expected in ((probe, probe_hits), (full, full_hits)):
                actual = {k for k in chosen if any(needle in line for line in tables[k])}
                check(actual == expected, (key, needle, sorted(actual), sorted(expected)))
    ids = {x["family_id"] for x in images}
    check(len(ids) == len(images) and ids == {k for k in groups if groups[k]["scan_url"]}, "Images")
    for image in images:
        key = image["family_id"]
        check(number_key(image["reference_on_scan"]) == groups[key]["number_key"] == image["number_key"], key)
        check(image["source_url"] == groups[key]["scan_url"], key)
        check(int(image["pdf_page"]) >= 1, key)
        check(any(x["url"] + "#page=" + image["pdf_page"] == image["source_url"]
                  and all(image[k] == x[k] for k in ("notice_date", "notice_reference", "authority",
                                                     "sha256", "captured_utc"))
                  for x in evidence[key]), key)
    supplement_file = data / "historical-attachments.csv"
    supplements = read(supplement_file)
    check(len(supplements) == 4, "Supplementary sample")
    hosts = {"authority_direct": {"www.aemps.gob.es"},
             "professional_relay": {"comlugo.org", "www.micof.es"}}
    additional = set()
    for item in supplements:
        key, digest = item["family_id"], item["sha256"]
        loc = urlparse(item["source_url"])
        check(key not in ids and key not in additional, key)
        check(loc.scheme == "https" and loc.hostname in hosts[item["host_type"]], key)
        check(item["authority"] == "AEMPS" and loc.fragment == "page=" + item["pdf_page"], key)
        check(number_key(item["reference_on_scan"]) == groups[key]["number_key"] == item["number_key"], key)
        check(digest not in digests and re.fullmatch(r"[a-f0-9]{64}", digest), key)
        check(date.fromisoformat(item["notice_date"]) <= datetime.fromisoformat(item["captured_utc"]).date(), key)
        for field in ("document_date", "valid_from", "valid_until"):
            if item[field]:
                date.fromisoformat(item[field])
        additional.add(key)
    extra_digests = {x["sha256"] for x in supplements}
    check(len(extra_digests) == len(additional), "Supplementary hashes")
    regional_file = data / "historical-regional-scans.csv"
    regional = read(regional_file)
    regional_groups, regional_digests, regional_pages = set(), set(), set()
    for item in regional:
        key = item["family_id"]
        check(key not in ids and key not in additional, key)
        check(item["authority"] == "La Rioja", key)
        check(number_key(item["reference_on_scan"]) == groups[key]["number_key"] == item["number_key"], key)
        day = date.fromisoformat(item["regional_notice_date"])
        for url_key, hash_key, time_key in (("source_url", "sha256", "captured_utc"),
                                             ("notice_url", "notice_sha256", "notice_captured_utc")):
            loc = urlparse(item[url_key])
            check(loc.scheme == "https" and loc.hostname in HOSTS[item["authority"]], key)
            check(re.fullmatch("page=[1-9][0-9]*", loc.fragment), key)
            check(re.fullmatch("[a-f0-9]{64}", item[hash_key]), key)
            check(day <= datetime.fromisoformat(item[time_key]).date(), key)
            regional_digests.add(item[hash_key])
        check(urlparse(item["source_url"]).fragment == "page=" + item["pdf_page"], key)
        page = (item["sha256"], item["pdf_page"])
        check(page not in regional_pages, key)
        regional_pages.add(page)
        regional_groups.add(key)
        for field in ("document_date", "valid_from", "valid_until"):
            if item[field]:
                date.fromisoformat(item[field])
    check(len(regional_groups) == 21 and len(regional_pages) == 22, "Regional sample")
    check(sum(r["family_id"] == "H050" for r in regional) == 2, "Two H050 variants")
    all_digests = digests | extra_digests | regional_digests
    represented = ids | additional | regional_groups
    check(len(represented) == 36 and len(all_digests) == 193, "Attachment counts")
    for item in refs + links + images + supplements + regional:
        for value in item.values():
            check(not value.lstrip().startswith(("=", "+", "-", "@")), "Unexpected spreadsheet formula")
            check("@" not in value and not value.startswith(("/", "file:", "../")), "Unexpected address or path")
    if authorities:
        files = {sha256(p.read_bytes()).hexdigest() for p in authorities.iterdir()
                 if p.is_file() and not p.is_symlink()}
        check(not digests - files, ("Missing authority bodies", sorted(digests - files)))
        check(not extra_digests - files, ("Missing supplementary bodies", sorted(extra_digests - files)))
        check(not regional_digests - files, ("Missing regional bodies", sorted(regional_digests - files)))
    same = [r for r in refs if r["comparison"] == "same_number"]
    totals = stats(refs)
    check((len(refs), len(same), len(images), len(digests), len(links)) == (124, 31, 11, 178, 185),
          "Unexpected sample sizes")
    check(totals["warning_text"] == {"key_hit": 88, "no_fragment_hit": 34, "fragment_only": 2},
          "Unexpected warning counts")
    check(totals["issuers"] == {"SUD": 94, "Rheinland": 30} and totals["probes"] == 118, "Issuer and probe totals")
    check(stats(same)["warning_text"] == {"key_hit": 28, "no_fragment_hit": 3}, "Comparison search results")
    return dict(all_groups=totals, explicit_comparisons=stats(same),
                numbered_scans=len(images) + len(supplements) + len(regional),
                groups_with_scans=len(represented), regional_scans=len(regional_pages),
                regional_groups=len(regional_groups), total_distinct_bodies=len(all_digests),
                all_hashes_checked=len(all_digests) if authorities else 0,
                primary_scans=len(ids), supplementary_scans=Counter(x["host_type"] for x in supplements),
                supplementary_hashes_checked=len(extra_digests) if authorities else 0,
                prior_case_probe_overlap=0, source_links=len(links), distinct_bodies=len(digests),
                warning_views_replayed=len(tables), authority_hashes_checked=len(digests) if authorities else 0,
                scope="No document judgments. Counts reflect the tables unless byte-identical inputs are supplied.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path, default=DATA, help="directory with historical CSVs")
    cli.add_argument("--prior", type=Path, default=DATA, help="directory with authority-notices.csv and warning-views.csv")
    cli.add_argument("--tools", type=Path, default=HERE, help="directory with trusted check_notices.py")
    cli.add_argument("--snapshots", type=Path, help="directory with the six issuer view snapshots")
    cli.add_argument("--authorities", type=Path, help="directory of authority bodies, matched by SHA-256")
    print(json.dumps(verify(**vars(cli.parse_args())), indent=2))
