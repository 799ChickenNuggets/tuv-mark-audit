#!/usr/bin/env python3
"""Check manual references offline. With local PDFs, also compare captured file hashes."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
DATA = HERE if (HERE / "component-examples.csv").is_file() else HERE.parent / "data"
HOSTS = {"Amazon": "m.media-amazon.com", "Kaufland": "media.cdn.kaufland.de", "OTTO": "d.otto.de"}


def require(ok, label):
    if not ok:
        raise ValueError(f"Check failed for {label}")


def check(folder=None):
    with (DATA / "component-examples.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == 5 and {r["example"] for r in rows} == {"C01", "C02", "C03", "C04", "C05"},
            "example set")
    verified = 0
    for r in rows:
        label = r["example"]
        url = urlparse(r["source_pdf"])
        require(url.scheme == "https" and url.netloc == HOSTS[r["host"]], label)
        require(re.fullmatch(r"[a-f0-9]{64}", r["sha256"]), label)
        require(0 < int(r["certificate_page"]) <= int(r["pages"]), label)
        if r["context_page"]:
            require(0 < int(r["context_page"]) <= int(r["pages"]), label)
        if folder:
            digest = sha256((folder / f"{label}.pdf").read_bytes()).hexdigest()
            require(digest == r["sha256"], label)
            verified += 1
    fields = ("reference", "report", "printed_date")
    require(len({tuple(r[k] for k in fields) for r in rows}) == 1, "shared fields")
    return {"pdfs": len(rows), "distinct_digests": len({r["sha256"] for r in rows}),
            "bed_manuals": sum(r["document"] == "bed manual" for r in rows),
            "hosts": len({r["host"] for r in rows}), "files_verified": verified,
            "limit": "Byte equality does not authenticate a certificate or confirm product coverage."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path, help="Folder containing C01.pdf through C05.pdf")
    print(json.dumps(check(parser.parse_args().pdfs), indent=2))
