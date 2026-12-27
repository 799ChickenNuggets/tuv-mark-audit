#!/usr/bin/env python3
"""Replay a fixed OCR pass on matching local images. No downloads or image output."""
import argparse
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tuv_audit import DATA, require, rows, sha256  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="local copies of any referenced WebP")
    parser.add_argument("--tessdata", type=Path, required=True, help="directory with eng.traineddata")
    parser.add_argument("--check", action="store_true", help="exit 1 for any difference from saved raw reads")
    args = parser.parse_args()
    import cv2 as cv
    import tesserocr as tess
    import onnxruntime
    onnxruntime.disable_telemetry_events()
    from rapidocr_onnxruntime import RapidOCR

    graphics = {x["sha256"]: x for x in rows(DATA, "graphics")}
    regions = rows(DATA, "regions")
    saved = {(x["graphic"], x["ref"]): x for x in rows(DATA, "ocr_baseline")}
    files = {}
    for p in args.files:
        d = sha256(p)
        require(d in graphics, f"{p.name}: differs from all seven captured bytes, refusing fixed boxes")
        files[graphics[d]["graphic"]] = (p, graphics[d])
    model = args.tessdata / "eng.traineddata"
    print("eng.traineddata SHA-256", sha256(model), file=sys.stderr)
    rapid = RapidOCR(intra_op_num_threads=2, inter_op_num_threads=1)
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["graphic","ref","tesseract","rapidocr"])
    mismatch = 0
    n = 0
    with tess.PyTessBaseAPI(path=str(args.tessdata),lang="eng",psm=tess.PSM.SINGLE_LINE) as api:
        api.SetVariable("tessedit_char_whitelist","ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")
        for gid, (p, g) in sorted(files.items()):
            pic = cv.imread(str(p),cv.IMREAD_GRAYSCALE)
            require(pic is not None and pic.shape == (int(g["height"]),int(g["width"])), gid)
            for box in (z for z in regions if z["graphic"]==gid):
                key = gid, box["ref"]
                x, y, w, h = [int(box[a]) for a in ("x","y","w","h")]
                img = cv.resize(pic[y:y+h,x:x+w],(round(w*48/h),48),interpolation=cv.INTER_CUBIC)
                padded = cv.copyMakeBorder(img,12,12,12,12,cv.BORDER_CONSTANT,value=255)
                api.SetImageBytes(padded.tobytes(),padded.shape[1],padded.shape[0],1,padded.shape[1])
                a = api.GetUTF8Text().strip()
                api.Clear()
                tr = rapid(img,use_det=False,use_cls=False,use_rec=True)[0]
                b = tr[0][0] if tr else ""
                output.writerow([*key, a, b])
                n += 1
                if (a,b) != (saved[key]["tesseract"], saved[key]["rapidocr"]):
                    print(gid, key[1], "differs from saved OCR", file=sys.stderr)
                    mismatch += 1
    print(f"{n} fields, {mismatch} differences from stored raw output", file=sys.stderr)
    return int(args.check and mismatch > 0)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ImportError, OSError, ValueError, RuntimeError) as e:
        print("Error:",e,file=sys.stderr)
        raise SystemExit(2)
