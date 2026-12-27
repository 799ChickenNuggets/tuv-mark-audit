# Reproduce the checks

Run these commands from the repository root with Python 3.10 or later. The default checks read local files and use the standard library. The optional [H036 PDF verifier](HISTORY.md#h036--what-the-pdf-displays-and-what-it-stores) has separate dependencies.

## 1. Check the published data

```sh
python3 tools/check_evidence.py
python3 tools/check_copies.py --files evidence/examples
python3 tools/screen.py --summary
python3 tools/compare_pairs.py
python3 tools/compare_images.py
python3 tools/check_history.py
python3 tools/comparisons.py --check
python3 tools/check_registry.py --check
python3 tools/check_followup.py --summary
python3 tools/check_components.py
python3 tools/check_notices.py
python3 tuv_audit.py verify
python3 tuv_audit.py extract examples/excerpt.txt
python3 -m unittest discover -s tests
```

| Check | Expected result |
|---|---|
| [Archive](../evidence/README.md) | 1,414 saved records, 80 principal sources, 258 page URLs and 3,493 repeated warning searches. |
| [Commercial screen](SCREENING.md) | 27 groups on 258 URLs. Four in the higher tier, 23 in the other. Omit `--summary` for JSON including all rules and counts. |
| [Masked pair review](../data/pairs.csv) | T08, T09 and T23 meet the same-copy requirements. T01 has a different comparison number. |
| [Expanded historical set](HISTORY.md) | 124 groups, 31 reported originals and 37 scans. The generated index must match the comparison table. |
| [Marketplace follow-up](EXPANDED.md) | Three scans across 106 of 194 selected pages. Omit `--summary` for JSON with every document count. |
| [Component examples](COMPONENTS.md) | Four bed manuals and one additional PDF. Supply `--pdfs DIR` to check the file contents. |
| [Warning search misses](WARNING-SEARCH.md) | 34 groups. The product register was checked separately for 29, using 37 queries. |
| [Worked examples](HISTORY.md#h057--face-masks-added-to-a-medical-certificate) | Five public files for two cases. Download or recheck exact files with `tools/check_copies.py`. |
| [Regulator notices](AUTHORITY-NOTICES.md) | Five findings and three comparison cases. The default checks the metadata only. |
| [Original study](FINDINGS.md) | 30 listings, seven distinct graphics, six repeated hashes, 13 regions, nine references and 54 appearances. |
| [Sample text](../examples/excerpt.txt) | Candidate IDs in JSON Lines. The input combines selected fields to illustrate parsing. |

These checks verify file identity, counts and relationships in the tables. The archive checker compares saved bytes to their manifest and repeats the searches on the filtered views. An extract cannot reconstruct the original HTML. No check can authenticate the document on behalf of the issuer.

## 2. Compare actual file bytes

Seven graphics from the initial study are [saved as captured](../evidence/earlier.md#the-first-30-listings). For a live comparison use the direct links in [examples.csv](../data/examples.csv). Avoid screenshots and automatic conversion or recompression.

```sh
python3 tuv_audit.py verify --images evidence/pilot
python3 tuv_audit.py identify evidence/pilot/I03.webp
```

The D01 and D09 originals both matched I03 at collection. A match returns prior readings for an exact digest. A different file returns `matched_graphic: null`. Inspect the live file before interpreting any difference. Some CDNs serve alternative formats, and sellers can change pages.

When all seven images are available with names `I01.webp` through `I07.webp`, run `python3 tuv_audit.py verify --images DIR`. Use `--data DIR` to select another directory with the [same table structure](DATA.md).

### Compare decoded images

Run `python3 tools/compare_images.py` to check the arithmetic in the [eight cross-site comparisons](../data/reuse-checks.csv). With Pillow installed, `python3 tools/compare_images.py --archive` remeasures all eight [saved pairs](../evidence/earlier.md#cross-site-image-comparisons) and checks each measurement against the table.

To measure two of your own upright, single-frame images, install Pillow in your environment and pass both paths.

```sh
python3 tools/compare_images.py first.png second.png
```

The tool checks SHA-256 and compares 8-bit RGBA samples at their native coordinates. It does not rescale, colour-correct or align images. It reports no pixel distance for different sizes. Image dimensions, file equality and per-channel differences describe the files, never legal authenticity.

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

Supported formats include selected A3, CU, HD, DD, SX, N8, N8A, E8A, G and V references. Revisions and letter prefixes are significant. The local lookup table covers the original study only.

## 4. Replay the two-engine baseline

Optional. The captured environment used Python 3.12, Tesseract 5.5.4 via tesserocr, and the versions in [requirements-replay.txt](../tools/requirements-replay.txt). Platform-specific wheels may differ. Supply your own local English Tesseract model. The reference `eng.traineddata` SHA-256 was `8280aed0782fe27257a68ea10fe7ef324ca0f8d85bd2fd145d1c2b560bcb66ba`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements-replay.txt
.venv/bin/python tools/replay.py --tessdata /path/to/tessdata --check evidence/pilot/I03.webp
```

Provide one or more matching WebPs. Each digest is processed once. The script refuses mismatched bytes, decodes grayscale, uses the fixed tight boxes and resizes each line to 48 pixels high with cubic interpolation. Tesseract uses 12 pixels of white padding, a single-line layout and an alphanumeric whitelist. RapidOCR uses recognition only. No contrast or threshold variants are selected in the baseline.

`--check` compares raw strings with the saved outputs. Differences can arise from decoding or engine versions. This tests repeatability. A repeatable reading can still be wrong. The publication includes all misses from that pass. Separate exploratory OCR included contrast, threshold and small box variations. No accuracy score was estimated.

## 5. Verify the claim separately

Use the [Rheinland register](https://www.certipedia.com/) and [SÜD Certificate Explorer](https://www.tuvsud.com/en-us/customer-hub/ps-cert/). Compare every model field and applicable date. Keep the prefix, suffix, revision, holder and document type visible when recording a result. Consult the issuing body for questions about brands, aliases and unlisted variants.
