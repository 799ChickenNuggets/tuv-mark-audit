# A heater on the scan, a spa in the register

**Three images carry real TÜV Rheinland base numbers for other holders and products.** One appears to have been altered. The issuer has yet to authenticate any of the three. An image conflict tells us nothing on its own about the safety of a physical product or who made the document.

This targeted follow-up took place on 27 December 2026. It is separate from the [30-listing artwork study](FINDINGS.md) and the [regulator-confirmed examples](AUTHORITY-NOTICES.md).

## What the images show

A base here means the printed letters plus eight digits. The final four digits are kept as a separate field. They were not independently verified.

| Image | Printed scope | Scope at the same base in [Certipedia](https://www.certipedia.com/) | Pages linking the image |
|---|---|---|---:|
| A1 | Auxiliary electric heater for a solar storage tank | Whirlpool bath | 71 |
| A2 | High-bay light | Electric cooler | 29 |
| A3 | Floodlight | Self-ballasted LED lamps under a different holder and models | 13 |

**A1 is the strongest lead.** A second heater document uses a different, closely spaced registration and report number. Its product, three model families and date agree with its own register entry. Both images have the same date and the same nine size values. The first has unusually uniform white areas around variable text. This combination warrants a comparison with the issue files. Common forms, image compression and authorised amendments remain possible explanations for individual features. The second image itself has an unresolved company-name difference.

The English and German versions of the spa record disagree on model codes. They agree on the holder, product class, order number and issue date. The essential conflict survives that discrepancy.

A2 and A3 each cite low voltage in the heading and electromagnetic compatibility in the body. The cooler record is dated more than two years after A2's printed issue date and shows as no longer valid. The lamp record for A3 was valid when checked. A full history of amendments, model aliases, licensing and test reports is needed.

**Nine further images have a weaker discrepancy.** Their digits led to records with different letter prefixes. Three of these images share a numeric core and have different suffixes. They remain separate from the three matches above. Four historical references to TÜV SÜD were reviewed separately and are excluded from all twelve.

## Why 113 appearances equal 106 pages

For a comparison, see [four bed manuals that include power-adapter paperwork](COMPONENTS.md). Those files are outside these counts.

Seven pages link both lighting scans. A page is counted once in each applicable row, then once in the union.

| Mutually exclusive group | Distinct product URLs |
|---|---:|
| A1 | 71 |
| A2 without A3 | 22 |
| A3 without A2 | 6 |
| Both A2 and A3 | 7 |
| Only different-prefix images | 80 |
| None of the twelve | 8 |
| **Total** | **194** |

The 194 pages came from four Ecer profiles selected **after** suspicious images surfaced. Five further requests redirected to a profile and were excluded. Of the 194 distinct final product URLs, 186 linked at least one of the twelve images and 106 linked A1, A2 or A3. This selection cannot estimate marketplace prevalence. Page counts measure repeated publication, never independent incidents, products sold or people exposed.

## What was checked

1. **Discovery.** Public search results, marketplace listings, supplier galleries and product PDFs were screened. The selected set uses image links found on Ecer. Copies on EveryChina and supplier sites corroborate the readings. The wider search has no defensible denominator.
2. **Reading.** OCR proposed characters for visual checking. The printed reference and report number were also found in the OCR of 30 renderings across the twelve documents. Reposted copies are dependent evidence. Unknown digits and report numbers require separate treatment.
3. **Linkage.** Exact image URLs were resolved from `data-original` or `src`. Each document counts once per final product URL. The twelve images have 375 page–image links. For 342, the complete reference also occurred in body text after retaining only letters A–Z and digits. Text on 29 heater pages had an extra letter. A shared gallery may include explicit scope limits. A link does not prove that visitors saw the image or that the trader claimed approval for that SKU.
4. **Register.** The prefix, holder, product, date, model and status were compared. Searches changing the last four digits of A1–A3 from `0001` to `0002` reached the same respective page and returned identical bytes. That result applies to these searches only. See [a case where the exact lookup matters](AUTHORITY-NOTICES.md#why-the-exact-version-matters).
5. **Public warnings.** No case match was located using 85 terms on each of five overlapping Rheinland tables and the indexed German SÜD list. Each source returned both of its positive control terms. Two lists from the same issuer can contain many of the same rows. The [Rheinland warning list](https://tuv.com/de-en/warning-list) is expressly incomplete. A missing match cannot establish novelty, lack of prior reports or approval.
6. **Exclusions.** A clearer copy of a cable document supported a different reading from the nearby page text. Its product, manufacturer and date agreed with the issuer entry. It was excluded. An expired record or a shared number alone is insufficient.

## Recount the pages

```sh
python3 tools/check_followup.py
python3 -m unittest discover -s tests
```

[Document groups](../data/followup-documents.csv) assign local labels A1–A3 and B1–B9. `K` groups encode shared digits. [Page groups](../data/followup-pages.csv) combine identical profile, image and repeated-text sets. Blank cells mean an empty set. The integer weight is the number of final URLs with that pattern. Profile labels G1–G4 apply only here.

**Release boundary.** The public data allow a recount. They cannot independently establish the OCR, original page linkage or document authenticity. Unresolved parties, images, identifiers, direct links and hashes for these twelve documents are withheld. A private evidence package preserves the inputs for the issuer. The [public authority examples](AUTHORITY-NOTICES.md) have separate sources.

The next useful evidence is an answer from the issuing body about the exact files, reports, revisions and permitted names. [Report suspected misuse privately](https://tuev-markenverbund.de/en/missbrauch-melden). Please avoid naming or contacting sellers based on this study.
