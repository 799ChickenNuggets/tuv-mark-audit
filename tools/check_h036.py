#!/usr/bin/env python3
"""Read only the H036 attachment, pinned by SHA-256. Requires pypdf and pypdfium2."""
from argparse import ArgumentParser
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import json

EXPECTED = "b095d1d7d24817298f9cb7668b1b68a19b8c253dc913b2b090f72c7a937f8a7b"
URL = "https://alertasps.aemps.es/alertasps/documentos/105632"
PAIRS = [
    ("certificate digits", "44166", "55978"),
    ("audit report", "71334592", "98255964"),
    ("date", "2015-07-13", "2019-03-14"),
    ("expiry", "2018-07-12", "2022-09-13"),
]


def check(value, error):
    if not value:
        raise ValueError(error)


def verify(path):
    body = path.read_bytes()
    check(sha256(body).hexdigest() == EXPECTED, "Expected the original H036 authority PDF")
    from io import BytesIO
    from pypdf import PdfReader
    import pypdfium2 as pdf
    page = PdfReader(BytesIO(body)).pages[0]
    text = page.extract_text()
    operations = page.get_contents().operations
    # In this specific capture the final white fills use page coordinates.
    regions, white = [], False
    for i, (args, op) in enumerate(operations):
        if op == b"g":
            white = args == [1]
        elif white and op == b"re" and operations[i + 1][1] == b"f":
            x, y, w, h = map(float, args)
            regions.append((i, x, y, x + w, y + h))
    check(len(regions) == 3, "Expected three white fills")
    fields = []
    with pdf.PdfDocument(body) as doc, closing(doc[0]) as pg, closing(pg.get_textpage()) as txt:
        def covering(token):
            with closing(txt.search(token)) as result:
                position = result.get_next()
                check(position and result.get_next() is None, token)
            start, length = position
            check(length == len(token), token)
            boxes = [txt.get_charbox(j) for j in range(start, start + length)]
            locations = [i for i, x, y, right, top in regions
                         if all(a >= x and b >= y and c <= right and d <= top for a, b, c, d in boxes)]
            check(len(locations) == 1, (token, locations))
            return locations[0]
        for field, beneath, visible in PAIRS:
            check(beneath in text and visible in text and text.index(beneath) < text.index(visible), field)
            region = covering(beneath)
            check(covering(visible) == region, field)
            check(any(op in (b"Tj", b"TJ") and visible in str(args)
                      for args, op in operations[region + 1:]), field)
            fields.append(dict(field=field, covered_text=beneath, later_visible_text=visible))
    return dict(case="H036", source=URL, sha256=EXPECTED, fields=fields,
                limit="This verifies text placement in one published file. Neither set is authenticated by this check.")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("pdf", type=Path, help=URL)
    print(json.dumps(verify(cli.parse_args().pdf), indent=2))
