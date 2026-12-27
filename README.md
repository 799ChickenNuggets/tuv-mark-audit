# Can a real TÜV number appear on the wrong product page?

**A solar heater scan points to a spa in the register.** A follow-up found three images with matching letters and eight digits but conflicting holders and products. They appeared across 106 distinct product pages in a targeted sample of 194. All three await authentication.

| What you can check | What the evidence supports |
|---|---|
| [Marketplace follow-up](docs/EXPANDED.md) | Three direct conflicts and nine different-prefix leads. Public counts can be reproduced without identifying the sellers. |
| [Four bed manuals, one adapter reference](docs/COMPONENTS.md) | Open the certificate pages hosted by Amazon, Kaufland and OTTO. A component can explain repeated paperwork. |
| [Five authority notices](docs/AUTHORITY-NOTICES.md) | Regulators documented particular falsified copies. Their numbers were absent from the issuer warning views checked. These are separate cases. |
| [Original artwork study](docs/FINDINGS.md) | Thirty selected listings, seven graphics and six linked examples. No confirmed misuse in this sample. |

[Plain-language summary for Reddit](docs/REDDIT.md) · [Correction process](CONTRIBUTING.md) · [Offline checks](#run-locally)

## Original artwork study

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

### Compare the anchor and sling artwork

1. Open the [marine anchor](https://dawsonlifting.en.made-in-china.com/product/XfsUwedJyCck/China-Dawson-Japan-Stock-Anchor-Marine-Anchor.html) and [webbing sling](https://dawsonlifting.en.made-in-china.com/product/GAuYmxfKjjhJ/China-Dawson-Endless-Type-Polyester-Webbing-Slings-En-1492-1.html) pages. The [example ledger](data/examples.csv) includes the direct image URLs captured for D01 and D09.
2. Compare the upper left and centre certificates with [AM 50451462](https://www.certipedia.com/certificates/50451462?locale=en) and [AM 50451460](https://www.certipedia.com/certificates/50451460?locale=en). Small print makes both readings provisional.
3. Check how the surrounding text connects the graphic to the product. Company credentials, component evidence and a model-specific approval have different meanings.

A separate [TÜV Rheinland warning](https://tuv.com/us-en/warning-list) illustrates confirmed falsification. Find the EPAC row for `AE 50679241 0001`. The [genuine base record](https://www.certipedia.com/certificates/50679241?locale=en) concerns PD fast chargers. This document was **outside** the marketplace sample. [Read the evidence and counterexamples](docs/FINDINGS.md).

## Run locally

Python 3.10+ suffices for text, hashing, consistency checks and tests. No account or network is needed for these commands.

```sh
python3 tuv_audit.py verify
python3 tools/check_followup.py
python3 tools/check_components.py
python3 tools/check_notices.py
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
- **check_followup.py** recounts the de-identified image and page groups. **check_notices.py** checks the public notice ledger and can replay the warning searches for reviewers holding the preserved pages.
- **check_components.py** checks the five document examples. With `--pdfs DIR` it also verifies local copies of the files.

The public files omit the two priority listing URLs, source HTML and third-party image copies. [The data dictionary](docs/DATA.md) describes the release boundary. Public reference numbers and example URLs may identify businesses.

## Before raising a concern

Check the issuer, full prefix, scope, model variants, holder, brand, relevant date and any separate approval. An expired scan or an empty search is insufficient for a public accusation. [Method](docs/METHODS.md) · [Correction process](CONTRIBUTING.md) · [Report a suspected mark to the TÜV Trademark Association](https://tuev-markenverbund.de/en/missbrauch-melden).

No automatic reporting, scraping or seller scoring is included. This repository does not grant rights to any third-party logo, scan or product photograph.
