# Reproducing the checks

For the [expanded sample](EXPANDED.md), run `python3 tools/check_followup.py` from the repository root. For the [authority notices](AUTHORITY-NOTICES.md), run `python3 tools/check_notices.py`. These datasets are separate from the original sample below.

The extractor also recognises selected historical N8, N8A and E8A forms, HD and DD references with eight digits, selected A3 and CU references, seven-digit hyphenated HD, DD and SX numbers, and selected G and V references with a revision. The letter prefix and revision remain part of the match. A recognized pattern is only a candidate. The original lookup table has no records added from the confidential follow-up.

## 1. Check the public release

Run from the repository root with Python 3.10+.

```sh
python3 -m unittest discover -s tests
python3 tuv_audit.py verify
python3 tuv_audit.py extract examples/excerpt.txt
```

The expected totals are 30 listings, seven distinct graphics, six repeated hashes, 13 selected regions, nine distinct references and 54 appearances. The sample text is a parser exercise assembled from individual fields. It is not a raw OCR result.

## 2. Compare actual file bytes

If you have the right to retain a source file, obtain it locally using the direct image URL in [examples.csv](../data/examples.csv). Avoid screenshots, automatic conversion to JPEG and recompression. Save the D01 and D09 files under different names.

```sh
python3 tuv_audit.py identify anchor.webp sling.webp
```

Both originals matched I03 at collection. A match returns prior readings for an exact digest. A different file returns `matched_graphic: null`. Inspect the live file before interpreting any difference. Some CDNs serve alternative formats, and sellers can change pages.

When all seven images are available with names `I01.webp` through `I07.webp`, run `python3 tuv_audit.py verify --images DIR`. The internal review package also supports `--data DIR`. A Git checkout alone does not include that private material.

## 3. Generate candidates from your own files

For plain text provide UTF-8 `.txt`. For images, install Tesseract with English data locally, then run the first command. For Apple Vision on macOS, compile the supplied Swift source using Apple's developer tools.

```sh
python3 tuv_audit.py extract photo.webp
swiftc -O tools/vision.swift -o vision
python3 tuv_audit.py extract --vision ./vision photo.webp
./vision --box 66,65,338,96 --scale 4 I05.webp
```

The last command uses coordinates for the specific I05 file. It outputs lines and boxes for inspection. A whole-image Vision pass on that file read `Z1A 14 11 89751 001`. The same pass on the lower-resolution six-document collage I04 yielded no recognized identifier. Empty candidate lists are expected on difficult images.

The tool reads files locally. Text is normalized with Unicode NFKC, matched within a single line and emitted as JSON Lines. File hashes detect exact duplicates. Candidate line numbers start at one. Vision line boxes use top-left normalized coordinates. A line box can include extra text.

The narrow parser supports selected Rheinland prefixes, historical and revision-style SÜD references, and explicitly labeled 10-digit mark IDs. Missing prefixes, split lines, unrelated number formats and glyph confusion can cause misses. No speculative character repair is performed. A local subset match cannot establish model coverage. `prefix_conflict` blocks a join when only the digits match. `absent_from_local_subset` says nothing about a live register.

## 4. Replay the two-engine baseline

Optional. The captured environment used Python 3.12, Tesseract 5.5.4 via tesserocr, and the versions in [requirements-replay.txt](../tools/requirements-replay.txt). Platform-specific wheels may differ. Supply your own local English Tesseract model. The reference `eng.traineddata` SHA-256 was `8280aed0782fe27257a68ea10fe7ef324ca0f8d85bd2fd145d1c2b560bcb66ba`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements-replay.txt
.venv/bin/python tools/replay.py --tessdata /path/to/tessdata --check anchor.webp
```

Provide one or more matching WebPs. Each digest is processed once. The script refuses mismatched bytes, decodes grayscale, uses the fixed tight boxes and resizes each line to 48 pixels high with cubic interpolation. Tesseract uses 12 pixels of white padding, a single-line layout and an alphanumeric whitelist. RapidOCR uses recognition only. No contrast or threshold variants are selected in the baseline.

`--check` compares raw strings with the saved outputs. Differences can arise from decoding or engine versions. This tests repeatability, not the correctness of any printed number. The publication includes all misses from that pass. Separate exploratory OCR included contrast, threshold and small box variations. No accuracy score was estimated.

## 5. Verify the claim separately

Use the [Rheinland register](https://www.certipedia.com/) and [SÜD Certificate Explorer](https://www.tuvsud.com/en-us/customer-hub/ps-cert/). Compare every model field and applicable date. Keep the prefix, suffix, revision, holder and document type visible when recording a result. Consult the issuing body for questions about brands, aliases and unlisted variants.
