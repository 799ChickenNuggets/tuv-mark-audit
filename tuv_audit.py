#!/usr/bin/env python3
"""Offline candidate extraction and consistency checks. Never decides certification."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(__file__).resolve().parent / "data"
# No fuzzy substitution. In particular S≠5, I≠1, O≠0 and AE≠AK.
SEP = r"[ \t-]*"
RH = re.compile(
    r"(?<!\w)(AN|AQ|AM|AE|AK|A3|BP|CU|HD|DD|S|R)" + SEP +
    r"([0-9]{8})(?:" + SEP + r"([0-9]{4}))?(?!\w)(?![ \t-]+[0-9]{4,}\b)"
)
RH_DASH = re.compile(r"(?<!\w)(HD|DD|SX)" + SEP + r"([0-9]{7}-[0-9]+)(?![\w-])")
OLD = re.compile(r"(?<!\w)(Z1A|M8A|N8A?|E8A)" + SEP + r"([0-9]{2})" + SEP +
                 r"([0-9]{2})" + SEP + r"([0-9]{5})" + SEP + r"([0-9]{3})(?!\w)")
NEW = re.compile(r"(?<!\w)(Z1A?|M8A?|G1|G2M?|G3M|V1)[ \t.-]*([0-9]{6})[ \t.-]*"
                 r"([0-9]{4})[ \t.]+REV\.?[ \t]*([0-9]{2})(?!\w)")
MARK = re.compile(r"(?<!\w)(?:CERTIPEDIA(?:[ \t]+ID)?|TEST[ \t]*MARK[ \t]+ID|"
                  r"PRÜFZEICHEN[ \t-]*ID|TÜV[ \t]+RHEINLAND[ \t]+ID|TUV[ \t]+RHEINLAND[ \t]+ID)"
                  r"[ \t:#-]*([0-9]{10})(?!\w)")
HEX = re.compile(r"[0-9a-f]{64}")
ENGINES = ("auto", "text", "tesseract", "vision")


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def extract(text):
    """Match within lines. Line numbers start at 1. Return candidates, never verdicts."""
    out = []
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = unicodedata.normalize("NFKC", raw).upper()
        found = []
        for pattern, kind in ((RH, "rheinland_candidate"), (RH_DASH, "rheinland_candidate"),
                              (OLD, "sud_historical_candidate"),
                              (NEW, "sud_revision_candidate"), (MARK, "mark_id_candidate")):
            for m in pattern.finditer(line):
                g = m.groups()
                sheet = None
                if pattern is RH:
                    base, sheet = f"{g[0]} {g[1]}", g[2]
                elif pattern is NEW:
                    base = f"{g[0]} {g[1]} {g[2]} Rev. {g[3]}"
                else:
                    base = " ".join(g)
                found.append((m.start(), dict(line=line_no, kind=kind, base=base, sheet=sheet,
                                              matched_normalized=m[0])))
        out.extend(d for _, d in sorted(found, key=lambda x: x[0]))
    return out


def rows(folder, name):
    with (Path(folder) / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        data = list(csv.DictReader(f))
    require(data and all(None not in x and None not in x.values() for x in data),
            f"{name}: empty file or malformed CSV")
    return data


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique(records, key):
    result = {x[key]: x for x in records}
    require(len(result) == len(records) and all(result), f"non-unique or empty {key}")
    return result


def compare(candidate, records):
    """A base number can have multiple pages. Keep them all. Disallow prefix swaps."""
    if candidate["kind"] == "mark_id_candidate":
        return {"relation": "different_identifier_type", "sources": []}
    hits = [x["source"] for x in records if x["base"] == candidate["base"]]
    if hits:
        return {"relation": "base_in_snapshot", "sources": hits}
    if candidate["kind"] == "rheinland_candidate":
        digits = candidate["base"].split()[1]
        if any(x["base"].split()[-1] == digits for x in records):
            return {"relation": "prefix_conflict", "sources": []}
    return {"relation": "absent_from_local_subset", "sources": []}


def scan(path, engine="auto", vision=None):
    p = Path(path).resolve(strict=True)
    require(p.is_file(), f"expected file {p.name}")
    require(p.stat().st_size <= 64 * 1024 * 1024, "file exceeds 64 MiB limit")
    if engine == "auto":
        engine = "text" if p.suffix.lower() == ".txt" else ("vision" if vision else "tesseract")
    if engine == "text":
        return p.read_text(encoding="utf-8-sig"), engine, None
    if engine == "vision":
        require(vision, "--vision must point to a compiled local tool")
        cmd = [str(Path(vision).resolve(strict=True)), "--", str(p)]
    else:
        cmd = ["tesseract", str(p), "stdout", "-l", "eng", "--psm", "11"]
    cp = subprocess.run(cmd, capture_output=True, text=True, timeout=90, check=False)
    require(cp.returncode == 0, f"{engine} failed on {p.name} (exit {cp.returncode})")
    if engine == "vision":
        d = json.loads(cp.stdout)
        return "\n".join(z["text"] for z in d["lines"]), engine, d["lines"]
    return cp.stdout, engine, None


def analyze(paths, engine="auto", vision=None, folder=DATA):
    """Emit one entry per input, cache duplicate bytes, expose no full source paths."""
    records = rows(folder, "records")
    cache, first = {}, {}
    for n, file in enumerate(paths, 1):
        digest = sha256(file)
        key = (digest, Path(file).suffix.lower() if engine == "auto" else engine)
        if key not in cache:
            text, used, lines = scan(file, engine, vision)
            candidates = extract(text)
            for c in candidates:
                c.update(compare(c, records))
                if lines:
                    c["line_box"] = lines[c["line"]-1]["box"]
            cache[key] = used, candidates
        used, candidates = cache[key]
        yield dict(input=n, name=Path(file).name, sha256=digest, duplicate_of=first.get(digest),
                   engine=used, candidates=candidates)
        first.setdefault(digest, n)


def identify(paths, folder=DATA):
    """Recognize exact image bytes. Return past readings separately from live OCR."""
    graphics = unique(rows(folder, "graphics"), "sha256")
    listings = rows(folder, "listings")
    regions = rows(folder, "regions")
    refs = unique(rows(folder, "references"), "ref")
    for p in paths:
        h = sha256(p)
        item = graphics.get(h)
        gid = item["graphic"] if item else None
        found = [dict(base=refs[r["ref"]]["base"], sheet=refs[r["ref"]]["sheet"] or None,
                      position=r["position"], reading=r["reading"],
                      verification=refs[r["ref"]]["verification"])
                 for r in regions if r["graphic"] == gid]
        yield dict(name=Path(p).name, sha256=h, matched_graphic=gid,
                   listing_refs=[l["case"] for l in listings if l["graphic"] == gid],
                   prior_readings=found)


def verify(folder=DATA, images=None):
    """Verify joins and source provenance relationships. No live requests."""
    folder = Path(folder)
    g = unique(rows(folder, "graphics"), "graphic")
    ls = unique(rows(folder, "listings"), "case")
    refs = unique(rows(folder, "references"), "ref")
    sources = unique(rows(folder, "sources"), "source")
    rr = unique(rows(folder, "records"), "source")
    regions = rows(folder, "regions")
    appearances = rows(folder, "appearances")
    reads = rows(folder, "ocr_baseline")
    require(len({x["sha256"] for x in g.values()}) == len(g), "duplicate graphic hash")
    counts = Counter(v["graphic"] for v in ls.values())
    require(set(counts) == set(g), "unknown or unreferenced graphic")
    for gid, item in g.items():
        require(re.fullmatch(r"I[0-9]{2}", gid) and HEX.fullmatch(item["sha256"]), gid)
        require(int(item["listing_count"]) == counts[gid], f"{gid}: count")
        require(ls[item["representative"]]["graphic"] == gid, f"{gid}: representative")
        if images:
            file = Path(images) / (gid + ".webp")
            require(file.stat().st_size == int(item["bytes"]) and sha256(file) == item["sha256"],
                    f"{gid}: image bytes differ")
    for k, item in ls.items():
        require(item["group"] == k[:1] and item["status"] in
                {"inquiry_no_banner", "no_longer_promoted"}, f"{k}: group or status")
        require(item["image_sha256"] == g[item["graphic"]]["sha256"], f"{k}: graphic digest")
        for t in ("en", "de", "image"):
            require(HEX.fullmatch(item[t+"_sha256"]), f"{k}: {t} digest")
            require(datetime.fromisoformat(item[t+"_utc"].replace("Z", "+00:00")).tzinfo,
                    f"{k}: missing timestamp offset")
    for k, src in sources.items():
        require(HEX.fullmatch(src["sha256"]) and urlparse(src["url"]).scheme == "https",
                f"{k}: source")
    for k, x in rr.items():
        require(x["url"] == sources[k]["url"] and x["base"] == sources[k]["subject"],
                f"{k}: registry join")
    require(sha256(folder / "S01.json") == sources["S01"]["sha256"], "S01 note digest")
    s = json.loads((folder / "S01.json").read_text(encoding="utf-8"))
    require(s["certificate"] == rr["S01"]["base"] and
            " ".join(s["models"]) == rr["S01"]["models"], "S01 note join")
    for r, ref in refs.items():
        ids = ref["source_ids"].split()
        require((ref["verification"] == "registered_base" and ids) or
                (ref["verification"] == "image_only" and not ids), f"{r}: unsupported verification")
        require(all(rr[sid]["base"] == ref["base"] for sid in ids), f"{r}: base mismatch")
        if ids:
            require(set(ids) == {sid for sid, v in rr.items() if v["base"] == ref["base"]},
                    f"{r}: missing scope page")
        c = extract((ref["base"] + " " + ref["sheet"]).strip())
        require(len(c) == 1 and c[0]["base"] == ref["base"] and
                (c[0]["sheet"] or "") == ref["sheet"], f"{r}: cannot parse reference")
    by_graphic = defaultdict(list)
    for r in regions:
        gid = r["graphic"]
        require(r["ref"] in refs and r["reading"] in {"assisted","clear"}, "unknown reference or label")
        by_graphic[gid].append(r["ref"])
        for prefix in ("", "context_"):
            x, y, w, h = (int(r[prefix+a]) for a in ("x","y","w","h"))
            require(0 <= x < x+w <= int(g[gid]["width"]) and
                    0 <= y < y+h <= int(g[gid]["height"]), f"{gid}: region out of bounds")
    def pairs(xs):
        return [(x["graphic"], x["ref"]) for x in xs]
    require(set(by_graphic) == set(g) and {x["ref"] for x in regions} == set(refs),
            "unlinked region")
    require(len(set(pairs(regions))) == len(regions) and Counter(pairs(regions)) ==
            Counter(pairs(reads)), "repeated or missing OCR line")
    expected = Counter((k, l["graphic"], r) for k, l in ls.items() for r in by_graphic[l["graphic"]])
    actual = Counter((x["case"],x["graphic"],x["ref"]) for x in appearances)
    require(expected == actual, "appearance expansion inconsistent")
    if (folder / "examples.csv").exists():
        for k, x in unique(rows(folder, "examples"), "case").items():
            require(x["image_sha256"] == ls[k]["image_sha256"], f"{k}: example digest")
            for key in ("en_url","de_url","image_url"):
                url = urlparse(x[key])
                require(url.scheme == "https" and (url.hostname or "").endswith(".made-in-china.com"),
                        f"{k}: unexpected example host")
    return dict(listings=len(ls), graphic_hashes=len(g), repeated_hashes=sum(n>1 for n in counts.values()),
                regions=len(regions), references=len(refs), appearances=len(appearances),
                registration=Counter(x["verification"] for x in refs.values()),
                status=Counter(x["status"] for x in ls.values()),
                classification=Counter(x["tag"] for x in ls.values()),
                image_files_verified=len(g) if images else 0)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("extract", help="read local images or UTF-8 OCR text and emit JSON Lines")
    a.add_argument("files", nargs="+", type=Path)
    a.add_argument("--engine", choices=ENGINES, default="auto")
    a.add_argument("--vision", type=Path, help="path to compiled tools/vision.swift")
    i = sub.add_parser("identify", help="compare local bytes with the seven captured image digests")
    i.add_argument("files", nargs="+", type=Path)
    b = sub.add_parser("verify", help="validate data joins, optionally against all seven image files")
    b.add_argument("--data", type=Path, default=DATA)
    b.add_argument("--images", type=Path, help="directory with I01.webp to I07.webp")
    try:
        args = parser.parse_args(argv)
        if args.cmd == "verify":
            print(json.dumps(verify(args.data, args.images), indent=2, sort_keys=True))
        else:
            results = (identify(args.files) if args.cmd == "identify" else
                       analyze(args.files, args.engine, args.vision))
            for x in results:
                print(json.dumps(x, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, IndexError, subprocess.SubprocessError, csv.Error) as e:
        print(f"Error: {e}",file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
