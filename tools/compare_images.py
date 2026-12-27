#!/usr/bin/env python3
"""Compare two local image grids without resampling. Requires Pillow for image input."""
from argparse import ArgumentParser
import csv
from collections import Counter
import hashlib
import json
from pathlib import Path

TABLE = Path(__file__).resolve().parents[1] / "data" / "reuse-checks.csv"


def compare_fields(left_size, right_size, same_file, changed=None, maximum=None):
    """Describe equality. There is deliberately no similarity threshold or fraud label."""
    if type(same_file) is not bool:
        raise ValueError("Expected a boolean for file equality")
    for dims in (left_size, right_size):
        if len(dims) != 2 or any(type(n) is not int or n <= 0 for n in dims):
            raise ValueError("Invalid dimensions")
    if tuple(left_size) != tuple(right_size):
        if same_file or changed is not None or maximum is not None:
            raise ValueError("No direct pixel comparison across different sizes")
        return "different sizes"
    if (type(changed) is not int or type(maximum) is not int or
            not 0 <= changed <= left_size[0] * left_size[1] or not 0 <= maximum <= 255 or
            (changed == 0) != (maximum == 0) or (same_file and changed)):
        raise ValueError("Inconsistent measurements")
    if same_file:
        return "identical files"
    return "different pixels" if changed else "identical pixels"


def measure(a, b):
    from PIL import Image, ImageChops

    def load(path):
        with Image.open(path) as raw:
            if (getattr(raw, 'n_frames', 1) != 1 or raw.getexif().get(274, 1) != 1 or
                    raw.mode not in {"RGB", "RGBA", "P", "L", "LA", "1"}):
                raise ValueError("Use upright single-frame 8-bit, palette or monochrome images")
            return raw.convert("RGBA")

    def digest(path):
        result = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                result.update(block)
        return result.digest()

    x, y = load(a), load(b)
    same = digest(a) == digest(b)
    changed = maximum = None
    if x.size == y.size:
        # Count a pixel once even when several channels differ. Include alpha.
        channels = ImageChops.difference(x, y).split()
        peak = channels[0]
        for channel in channels[1:]:
            peak = ImageChops.lighter(peak, channel)
        changed = x.width * x.height - peak.histogram()[0]
        maximum = peak.getextrema()[1]
    result = compare_fields(x.size, y.size, same, changed, maximum)
    return dict(width_a=x.width, height_a=x.height, width_b=y.width, height_b=y.height,
                same_file=int(same), changed_pixels=changed, max_channel_difference=maximum, result=result)


def replay(path=TABLE):
    with path.open(encoding="utf-8-sig", newline="") as src:
        items = list(csv.DictReader(src))
    counts = Counter()
    seen = set()
    for r in items:
        if r['pair'] in seen or r['same_file'] not in ('0','1'):
            raise ValueError("Duplicate pair or invalid equality value")
        seen.add(r['pair'])
        changed, peak = [None if r[k]=='' else int(r[k]) for k in ('changed_pixels','max_channel_difference')]
        value = compare_fields((int(r['width_a']), int(r['height_a'])),
                               (int(r['width_b']), int(r['height_b'])),
                               r['same_file']=='1', changed, peak)
        if value != r['result']:
            raise ValueError("Inconsistent row " + r["pair"])
        counts[value] += 1
    return counts


def remeasure_archive():
    """Recompute every published pixel measurement using the saved images."""
    with TABLE.open(encoding="utf-8-sig", newline="") as stream:
        expected = {r['pair']: r for r in csv.DictReader(stream)}
    with TABLE.with_name('reuse-sources.csv').open(encoding="utf-8-sig", newline="") as stream:
        pairs = list(csv.DictReader(stream))
    if len(pairs) != len(expected) or {r['pair'] for r in pairs} != expected.keys():
        raise ValueError("Missing or repeated source pair")
    root = TABLE.parents[1]
    for pair in pairs:
        images = []
        for side in ('first', 'second'):
            path = (root / pair[side]).resolve()
            if not path.is_relative_to(root / 'evidence'):
                raise ValueError("Unexpected image path")
            if hashlib.sha256(path.read_bytes()).hexdigest() != pair[side + '_sha256']:
                raise ValueError("Unexpected image bytes for " + pair['pair'])
            images.append(path)
        observation = measure(*images)
        for key, value in observation.items():
            if ('' if value is None else str(value)) != expected[pair['pair']][key]:
                raise ValueError("Measurement differs for " + pair['pair'] + " / " + key)
    return replay()


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('images', type=Path, nargs='*', help="two image paths, or omit both to check the table")
    cli.add_argument('--archive', action='store_true', help="remeasure the eight saved pairs with Pillow")
    args = cli.parse_args()
    if args.archive and args.images:
        cli.error("--archive takes no positional images")
    if args.archive:
        print(json.dumps({"table_only": False, "counts": remeasure_archive()}, indent=2))
    elif not args.images:
        print(json.dumps({"table_only": True, "counts": replay()}, indent=2))
    elif len(args.images) == 2:
        print(json.dumps(measure(*args.images), indent=2))
    else:
        cli.error("Supply either zero paths or exactly two")
