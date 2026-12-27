#!/usr/bin/env python3
"""Check the H057 and H095 receipts. Only --fetch contacts third-party sites."""
from argparse import ArgumentParser
import csv
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import build_opener, HTTPRedirectHandler, Request

TABLE = Path(__file__).resolve().parents[1] / "data" / "example-copies.csv"
URLS = (
    "https://www.micof.es/bd/archivos/archivo17140.pdf",
    "https://www.asiandragonintl.com/inventory/other/2022/dragon-144026A.pdf",
    "https://www.eyoung.cc/uploadfiles/128.1.164.122/webid1105/uploadimage/202303/2361679909929734.jpg",
    "https://www.riojasalud.es/files/content/servicios/farmacia/info-general/notas-alertas/2020/ALERTAS%20PRODUCTOS%20SANITARIOS%20N%C2%BA%20392-400-2020%2C%20PRODUCTOS%20SANITARIOS%20RELACIONADOS%20CON%20EL%20COVID-19%2C%20DETECTADOS%20EN%20EL%20MERCADO%20%28INCUMPLIMIENTO%20REGULACI%C3%93N%29.pdf",
    "https://www.xttongda.com/uploads/20210628/c95b54f33647cd25cad4f42741c19d13.jpg",
)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def rows(table=TABLE):
    with table.open(encoding="utf-8-sig", newline="") as stream:
        data = list(csv.DictReader(stream))
    if tuple(r["url"] for r in data) != URLS:
        raise ValueError("Unexpected source list")
    expected = {
        "H057": ("DD 60132306 0001", "15096329 002", "2018-09-11"),
        "H095": ("DD 60135422 0001", "15083140 006", "2019-07-16"),
    }
    locators = [("H057-alert.pdf", "2"), ("H057-comparison.pdf", "12"),
                ("H057-manufacturer.jpg", ""), ("H095-alert.pdf", "13"),
                ("H095-manufacturer.jpg", "")]
    if [(r["filename"], r["pdf_page"]) for r in data] != locators:
        raise ValueError("Unexpected filename or page")
    for row in data:
        if (row["reference"], row["report"], row["issue_date"]) != expected[row["group"]]:
            raise ValueError("Check the fields again")
        if not row["filename"].startswith(row["group"] + "-"):
            raise ValueError("Group does not match local name")
        if not (re.fullmatch("[a-f0-9]{64}", row["sha256"]) and 0 < int(row["bytes"]) < 8_000_000):
            raise ValueError("Invalid receipt")
    return data


def verify(row, value):
    if len(value) != int(row["bytes"]) or sha256(value).hexdigest() != row["sha256"]:
        raise ValueError("Bytes differ from the capture for " + row["url"] + ". Recheck the source.")


def check_folder(root, download=False, group=None):
    items = rows()
    if download:
        root.mkdir(parents=True, exist_ok=True)
    for row in items:
        if group and row["group"] != group:
            continue
        path = root / row["filename"]
        if path.is_file():
            with path.open("rb") as stream:
                verify(row, stream.read(int(row["bytes"]) + 1))
        elif download:
            request = Request(row["url"], headers={"User-Agent": "TUV-document-review/1.0"})
            with build_opener(NoRedirect()).open(request, timeout=30) as response:
                raw = response.read(int(row["bytes"]) + 1)
            verify(row, raw)
            with path.open("xb") as stream:
                stream.write(raw)
        else:
            raise FileNotFoundError(path)
        location = "page " + row["pdf_page"] if row["pdf_page"] else "standalone image"
        print(f"Matched {path.name}, {location}. Manual observation — {row['observed_field']}.")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--case", choices=["H057", "H095"], help="limit the file check to one example")
    source = cli.add_mutually_exclusive_group()
    source.add_argument("--files", type=Path, help="directory with the recorded filenames")
    source.add_argument("--fetch", type=Path, help="download to a separate directory and check each file")
    args = cli.parse_args()
    if args.files or args.fetch:
        check_folder(args.files or args.fetch, bool(args.fetch), args.case)
    else:
        entries = rows()
        print("Metadata only. Use --files or --fetch for the byte comparison.")
        for row in entries:
            if not args.case or row['group'] == args.case:
                print(row['filename'], row['sha256'], row['url'])
    print("Visual interpretation and authenticity require separate review.")
