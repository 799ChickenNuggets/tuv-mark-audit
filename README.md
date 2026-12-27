# Can a real TÜV number appear on the wrong product page?

**Yes. A marine anchor and a webbing sling used the exact same certificate graphic.** Two small documents in that graphic correspond to real TÜV Rheinland records for slings. The image appears to be company marketing. Its presence does not establish that the seller claimed those documents certified the anchor.

This project documents a targeted review of public Made-in-China.com listings on **27 December 2026**. It includes an offline image-matching and OCR tool, a reviewable dataset, six linked listing examples and a guide to checking claims. This is an independent investigation with no TÜV affiliation.

| Unit | Count | What it tells us |
|---|---:|---|
| Distinct listing IDs | 30 | Four catalogs, English and German copies counted once |
| Unique graphics | 7 | Six occurred byte-for-byte on multiple listings |
| Document references read | 9 | Five registered TÜV Rheinland bases and four historical TÜV SÜD readings |
| Priority checks | 2 | One charger and one lashing belt listing need model or brand clarification |
| Issuer-confirmed misuse in this sample | 0 | No conclusion about safety or the wider marketplace |

**The selection deliberately favored repeated artwork.** There is no estimate of platform prevalence, false positive rate or certification compliance.

## Inspect the strongest comparison

1. Open the [marine anchor](https://dawsonlifting.en.made-in-china.com/product/XfsUwedJyCck/China-Dawson-Japan-Stock-Anchor-Marine-Anchor.html) and [webbing sling](https://dawsonlifting.en.made-in-china.com/product/GAuYmxfKjjhJ/China-Dawson-Endless-Type-Polyester-Webbing-Slings-En-1492-1.html) pages. The [example ledger](data/examples.csv) includes the direct image URLs captured for D01 and D09.
2. Compare the upper left and centre certificates with [AM 50451462](https://www.certipedia.com/certificates/50451462?locale=en) and [AM 50451460](https://www.certipedia.com/certificates/50451460?locale=en). Small print makes both readings provisional.
3. Check how the surrounding text connects the graphic to the product. Company credentials, component evidence and a model-specific approval have different meanings.

A separate [TÜV Rheinland warning](https://tuv.com/us-en/warning-list) illustrates confirmed falsification. Find the EPAC row for `AE 50679241 0001`. The [genuine base record](https://www.certipedia.com/certificates/50679241?locale=en) concerns PD fast chargers. This document was **outside** the marketplace sample. [Read the evidence and counterexamples](docs/FINDINGS.md).

## Run locally

Python 3.10+ suffices for text, hashing, consistency checks and tests. No account or network is needed for these commands.

```sh
python3 tuv_audit.py verify
python3 tuv_audit.py extract examples/excerpt.txt
python3 -m unittest discover -s tests
```

With a local copy of a source image, use its actual path in place of `graphic.webp`.

```sh
python3 tuv_audit.py identify graphic.webp
python3 tuv_audit.py extract graphic.webp
```

- **identify** compares SHA-256 with the seven known graphics. A match returns earlier readings. A resized or re-encoded image can have a different hash.
- **extract** runs local Tesseract for images or parses UTF-8 text. [Apple Vision and repeatable field OCR](docs/REPRODUCE.md) are optional. A result is a search lead.
- **verify** checks the data relationships. Use `--images DIR` to check all seven original files when available. Without that flag, it reports zero image files verified.

The public files omit the two priority listing URLs, source HTML and third-party image copies. [The data dictionary](docs/DATA.md) describes the release boundary. Public reference numbers and example URLs may identify businesses.

## Before raising a concern

Check the issuer, full prefix, scope, model variants, holder, brand, relevant date and any separate approval. An expired scan or an empty search is insufficient for a public accusation. [Method](docs/METHODS.md) · [Correction process](CONTRIBUTING.md) · [Report a suspected mark to the TÜV Trademark Association](https://tuev-markenverbund.de/en/missbrauch-melden).

No automatic reporting, scraping or seller scoring is included. This repository does not grant rights to any third-party logo, scan or product photograph.
