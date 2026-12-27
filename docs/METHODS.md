# How the 30 original listings were checked

This method covers the [Made-in-China.com study](FINDINGS.md). The [Ecer comparison](EXPANDED.md#how-the-comparison-worked) used a separate sample and counted distinct product URLs.

OpenAI Codex assisted with public searches, coding, image comparisons, tests and writing. The published scripts run locally. OCR readings were checked against images and issuer records where possible.

## Scope and sampling

On 27 December 2026, public web search was used to find B2B listings with TÜV or GS wording and visible document graphics. Related offers within the same supplier catalogs were followed to find repeated art, products in other categories and plausible counterexamples. This was an exploratory search. There was no fixed sampling frame, randomization or exhaustive crawling.

The final analysis retained **30 distinct platform IDs** for which a reference could be read or compared, the image was available and the page could be paired across languages. This is the analyzed subset. There is no denominator for all listings encountered. The search favored reuse by design. Language, indexing, legibility, access, seller clustering and selection of visible cases limit inference.

Four supplier catalogs were examined. English and German copies with the same numeric platform ID and the same selected image URL count once. Counts include multiple offers for a model. Language and an EU plug are weak market signals. No test order, delivery, import or physical inspection occurred.

## From a page to a document

1. **Capture.** Preserve request URL, final URL, HTTP outcome, UTC completion time and the SHA-256 of the response body after HTTP decompression. Save the original image bytes before OCR. Collection used public HTTPS pages without an authenticated account. Collection timestamps are not independently certified.
2. **Associate.** For these pages, compare the numeric `J-data-pid` value, title, named supplier, model or item field, brand and the selected image in the product-description HTML. The image index is zero-based among the `img` elements below a `div` whose class contains `rich-text `. Prefer `data-original` over `src`. Expand a protocol-relative address with HTTPS. Localized text can differ even when the image is identical.
3. **Separate status from availability.** Seven pages explicitly said the product was no longer promoted. On the other 23, the HTML included an inquiry control without that notice. The notice wins if both occur. No inference about inventory, removal reason or present availability follows.
4. **Deduplicate.** Group identical response bytes by SHA-256. Keep visually related images of different sizes or offsets separate. Record the tight text box and a larger context box within each graphic. Seven files contain 13 reviewed regions, which expand to 54 listing-to-reference links. Those links are dependent observations.
5. **Read.** Inspect the full image and enlarge relevant fields. Run local Apple Vision, Tesseract and RapidOCR passes. Retain raw outputs, compare related graphics and check any plausible issuer records. Report small or uncertain text as assisted. Leave other unreadable fields unresolved. No generative restoration was used.
6. **Check the issuer.** Preserve the prefix and leading zeros. Record any sheet or revision separately where applicable. Compare the issuer, document type, holder, scope, model list, dates and status. Follow all available pages of the selected record, look for other approvals and distinguish test-mark IDs, report numbers, supplier audits and product certificates.
7. **Look for an innocent explanation.** Consider component coverage, authorized brand variants, a later record, differences between order codes and model names, and a general company showcase. Classify the page according to the remaining question. No automated fraud label is produced.

## Reading strength and validation

- **Clear** describes a legible field. **Assisted** records a reading informed by another image, a manufacturer's copy or a plausible registry result. The latter is vulnerable to confirmation bias. Check with an original before adverse action.
- **Registered base** means an issuer record was found for that base, including its prefix. It does not validate the pictured sheet, the integrity of a scan or its use on a particular item.
- **Image only** means the historical reference was read from the marketplace graphic without independent confirmation of that document. A later record remains separate.
- A [TÜV Rheinland test-mark ID](https://tuv.com/gb-en/consumer-products-retail/product-categories/certipedia-information-page) can relate to multiple certificates. A numeric-only search may also retrieve a record with another prefix. The parser refuses to join such collisions.

Only the five selected TÜV Rheinland base numbers have matching records in the sample. The four historical TÜV SÜD references include one attestation. The separate issuer warning was used to demonstrate a documented falsification and was excluded from case counts.

## Limits of the OCR comparison

No machine-learning model was fitted. The manually selected fields and registry-assisted readings are not an independent test set. Multiple revisions and duplicated pixels can inflate performance. The stored [raw OCR comparison](../data/ocr_baseline.csv) uses the first fixed preprocessing pass on each selected field, including misses. It illustrates error modes. There is no claim of precision, recall or calibrated confidence.

## What readers can verify

The tables include local case IDs, text read from the graphics, image hashes, pixel positions, issuer records and [six public examples](../data/examples.csv). Links to comparison listings and issuer records can identify businesses. The [archive index](../evidence/index.csv) joins source receipts to the [seven saved graphics](../evidence/earlier.md#the-first-30-listings) and page extracts.

A matching hash establishes that a file has the same bytes as the recorded copy. It cannot establish the file’s origin, capture time or accuracy. A changed live page cannot establish what appeared there previously.

[Back to the investigation](../README.md) · [Run the checks](REPRODUCE.md) · [Corrections](../CONTRIBUTING.md)
