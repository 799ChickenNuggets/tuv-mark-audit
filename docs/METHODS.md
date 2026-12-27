# How the review was done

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

## What was and was not tested

No machine-learning model was fitted. The manually selected fields and registry-assisted readings are not an independent test set. Multiple revisions and duplicated pixels can inflate performance. The stored [raw OCR comparison](../data/ocr_baseline.csv) uses the first fixed preprocessing pass on each selected field, including misses. It illustrates error modes. There is no claim of precision, recall or calibrated confidence.

A future benchmark should predefine eligibility and abstention, use independent transcription with adjudication, group by supplier and artwork family across splits, hold out later captures, and report exact prefix, base and sheet recovery separately by resolution and language. Include blank images and unrelated ID formats. Compare every method on the same held-out items.

## Retention and disclosure

The public release includes pseudonymous case IDs, identifiers read from images, hashes, positions, public issuer metadata and six example URLs. Those URLs and issuer records can identify companies. It excludes original scans, full HTML, contacts, and direct links to the two priority listings. The private evidence package preserves detailed crosswalks. Public users cannot verify every historical capture from this repository alone.

A changed live page or failed request does not invalidate a historical capture. A matching hash proves equality of bytes given the recorded digest. It does not by itself prove origin, time or truth. For corrections, see [Contributing](../CONTRIBUTING.md).
