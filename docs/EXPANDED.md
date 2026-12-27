# Three certificate images that disagree with the register

The same letter prefix and eight digits appear in the scan and in [TÜV Rheinland’s Certipedia](https://www.certipedia.com/) for each of the three images below. In each case the holder and product differ. These are **unresolved discrepancies**. The public records alone cannot establish forgery, seller intent or product safety.

## What the images show

| Image | Printed scope | Register entry | Pages |
|---|---|---|---:|
| A1 | Auxiliary electric heater for a solar storage tank | Whirlpool bath | 71 |
| A2 | High-bay light | Electric cooler | 29 |
| A3 | Floodlight | Self-ballasted LED lamps under another holder and model range | 13 |

### A1 · A heater and a hot tub

A second heater scan helped put the first in context. The two scans have the same date, the same nine size values and very similar registration and test report numbers. The second scan’s product, three model families and date agree with its own register entry. Its company name still differs.

The first scan has unusually uniform white areas around some text. That raises the possibility of editing. Standard forms, compression and authorized changes could explain individual features. Neither scan establishes how the other was made.

The English and German versions of the hot tub record disagree on model codes. They agree on the holder, product class, order number and issue date.

### A2 and A3 · Two lighting documents

Both headings cite low voltage. The body text refers to electromagnetic compatibility. The cooler record was issued more than two years after A2’s printed date and showed as no longer valid. The lamp record for A3 showed as valid on 27 December 2026.

### What the search can miss

Changing the final four digits of each of the three references from `0001` to `0002` led to the same respective page with identical file contents. Those results support a comparison of the prefix and eight digits only. A complete match would also require the exact document version and its permitted models and brands.

[In another case](AUTHORITY-NOTICES.md#why-the-exact-version-matters), the full reference and eight digits alone produced different status results. Search behavior can vary by record.

## Why 113 appearances equal 106 pages

Seven pages linked both lighting scans. Counting each page once gives **71 + 29 + 13 − 7 = 106**.

| Exclusive group | Distinct product URLs |
|---|---:|
| Heater | 71 |
| High-bay light without floodlight | 22 |
| Floodlight without high-bay light | 6 |
| Both lighting images | 7 |
| Only images with a different letter prefix | 80 |
| None of the twelve images | 8 |
| **Total** | **194** |

On 27 December 2026, four Ecer profiles were selected **after** discrepancies surfaced. Five further requests redirected to a profile and were excluded. Of the 194 distinct final product URLs, 186 linked at least one of the twelve images. A shared gallery can appear on dozens of pages. A link alone cannot establish that the seller claimed a particular model was certified or that anyone bought it.

The [original 30 listings](FINDINGS.md), [bed manuals](COMPONENTS.md) and [authority notices](AUTHORITY-NOTICES.md) are separate samples. None of these counts estimates how common the problem is across a marketplace.

## How the comparison worked

1. **Find the images.** Public search results, marketplace listings, supplier galleries and product PDFs led to the selected Ecer pages. Copies on EveryChina and supplier sites helped check the small print. Reposts of the same image count as one document.
2. **Read the fields.** Optical character recognition (OCR) and visual checks covered 30 renderings of twelve documents. Both the printed reference and the test report number were recoverable in the OCR for all 30 renderings.
3. **Check page links.** The image addresses came from `data-original` or `src`. Each document counts once per final product URL. Across the twelve images there were 375 page–image links. For 342, the complete printed reference also appeared in the page text after removing punctuation and spaces and normalizing case. On 29 heater pages the text contained an extra letter.
4. **Keep partial matches separate.** Nine further images shared digits with records carrying different letter prefixes. Three of the nine shared a numeric core and had different suffixes. Four historical TÜV SÜD references were reviewed separately and are outside the twelve.
5. **Check alternatives.** A clearer copy of a cable document supported a different reading from the nearby page text. Its product, manufacturer and date agreed with the issuer entry, so it was excluded.
6. **Check public warnings.** A search of 85 terms in each of five overlapping Rheinland tables and the indexed German SÜD text produced no relevant match. Each source returned both known control terms. [Rheinland’s list](https://tuv.com/de-en/warning-list) is expressly incomplete. A missing entry cannot establish approval or novelty.

## Recount the pages

```sh
python3 tools/check_followup.py --summary
```

[Document groups](../data/followup-documents.csv) assign labels A1–A3 and B1–B9. A shared `K` code means the images have the same digits. [Page groups](../data/followup-pages.csv) combine identical profile, image and repeated-text sets. Each row’s weight is the number of final URLs with that pattern. Profile labels G1–G4 apply only here.

To avoid identifying businesses through unresolved claims, the tables omit the image files, URLs, registration numbers and hashes. Anyone can reproduce the counts. Independently checking the OCR, page links or authenticity would require the original material.

[Back to the investigation](../README.md) · [Check a certificate](CHECK.md) · [Data dictionary](DATA.md)
