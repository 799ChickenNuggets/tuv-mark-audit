# How the two categories work

**27 document groups on 258 commercial pages.** Three groups have paired copies with materially different text and a register entry supporting one version. A fourth rests on circumstantial evidence. The other 23 have unresolved discrepancies. No newly screened document has been confirmed counterfeit by its issuer in this investigation.

[Review the 30 decisions](../data/screen.csv) · [Check the pairs](../data/pairs.csv) · [Run the review](../tools/screen.py) · [Examine known cases](HISTORY.md)

## Read the results first

| Category | Groups | Distinct page URLs | Meaning |
|---|---:|---:|---|
| Likely fraud | 4 | 80 | Documentary evidence suggests a material alteration. Three strong pairs account for nine URLs. |
| Suspicious | 23 | 180 | A specific inconsistency remains unresolved. It may have an ordinary explanation. |

These are priorities for checking documents. They carry no numerical probability and make no finding about intent, a seller’s conduct, safety, conformity or legal liability. A page may repeat a range-wide gallery. Its presence does not establish a claim about every product on that page.

### The strongest evidence

| Group | Details held constant | What changes | Independent check |
|---|---|---|---|
| T09 · Lifting equipment | Printed registration, report, date, holder and six model codes | Chain block on one copy, flat woven lifting sling on another | The register lists a sling with those codes. A second pair of report covers shows the same split. |
| T08 · Cable ties | Registration range, secondary reference, appendix version, date and five technical rows | Both licence holder and factory, including their addresses | The register supports the holder on one copy. Both versions use the same product class. |
| T23 · Round sling | Full registration, report, date, model and a 15-digit serial number | Both name and address change in the holder field | The register supports the holder, product, model and date on one copy. |
| T01 · Solar heater | Two scans share a date and nine size choices under **different** references | The first scan’s holder and tank heater disagree with a register entry for a spa | The second scan aligns with its own register on product, model families and date. Its holder also differs. |

T08, T09 and T23 use comparison copies from commercial sites. None came directly from the issuer. A later amendment, an authorised parallel version or a supply arrangement could change the assessment. In T09, the same general seller gallery may carry unrelated product documents. Only the conflicting copies count. A separate approval for a genuine chain hoist has different models.

T01 is the least certain. On one unscaled image, 5,732 of 5,742 pixels immediately below the holder were pure white, compared with three of 3,146 in adjacent strips. The region was selected **after viewing** the scan. Layout, compression and legitimate editing are plausible explanations. This observation alone carries no weight. It adds context to the double mismatch and a separately registered heater with the same unusual variant pattern. The evidence cannot establish which image came first. Requiring paired copies moves T01 to Suspicious.

### What else turned up

| Groups | Issue | What could resolve it |
|---|---|---|
| T02–T03 | Two lighting scans name other holders and products than the register. One points to an electric cooler. Both headings and operative text refer to different directive subjects. | Original forms and revisions. The cooler record is more than two years later. |
| T04–T05 | Electromagnetic compatibility headings and operative text cite different editions. | A template error, transition note or issue file. |
| T06 | A separately cited licence for a light fitting names another holder and model family. | Licensed production, historical names and model schedules. |
| T07 | Three refrigerator images in one report family cite electromagnetic compatibility in the heading and low voltage in the operative text. | The original forms. A different prefix prevents an issuer match on the digits alone. |
| T10, T22 | A lever hoist and a ratchet tie-down have apparent holder discrepancies. The tie-down image is small. | Issuer copies, name history and supply agreements. |
| T11–T13, T15–T16, T21 | Six sets of lifting documents display local sales codes in place of or in addition to the registered types. | An authorised mapping from the sales codes to tested models. |
| T14 | One 10-tonne hoist page links a file whose listed ratings stop at 5 tonnes. Its sales code is absent. | Corrected download or separate approval. Six other pages carry the same document group. |
| T17–T18 | Declarations for two German welding glove variants cite the standard articles’ type examinations. The variants describe reinforced seams. | The technical file may include both constructions. |
| T19 | Two German wheel loader sheets cite an approval that lists four other models. | Another record for the same holder already lists one of the two. A copied reference is plausible. |
| T20 | A German shop links a system certificate covering three capacities. It omits the roughly 2 kWh size offered. | A separate battery paper lists that size. The complete system needs its own scope check. |
| T24–T25 | The same two sites as T23 show two additional scans. The holder differs from both register entries. Dates and distinctive model lists agree. | Check all original grants and brand licences. This is one shared gallery with three separate report references. |
| T26 | Two inverter reports carry the same reference but differ in client, dates and models. One has an order that can be traced through a certificate letter to the register. A product link also points to another model family. | Check the report issue log. The files suggest a common production site. Co-licensing or revisions remain possible. |
| T27 | A hand-hoist scan lists 1, 2, 3 and 5 tonnes. The base record, a related approval and two later entries all omit 2 tonnes. | Check the original annex and registry completeness. A later entry displays a future issue date. The image is on one product-range page, with no attributed individual offer. |

The Mexican lifting-equipment set accounts for 40 URLs across two portals. Seven groups cover ten directly linked registration references. One pair of PDFs displays 19 sales codes over eight underlying model identifiers matching the register. In another set an extra text layer adds codes over a blank area. Both mappings could be legitimate. Different distributor identifiers, masking and PDF layers by themselves do not establish deception. T16 relies on a transcription of the TÜV SÜD result for the exact revision.

Four groups concern declarations, sales sheets or the choice of a linked download. Twenty-two concern scans or an annex. One concerns a test report. A citation error and alteration of an issuer document are different questions.

## How to repeat the search

One discovery pass ran local OCR on 1,350 inputs, comprising 498 image files and 852 rendered PDF pages. Those files had 1,271 distinct digests. Native PDF text and supplier tables also supplied leads. This is a workload measure for one search stream. The inputs include repeated versions, annexes, controls and unrelated pages. They are unsuitable as a denominator for the 27 findings.

1. **Start with the claim.** Search product pages, supplier galleries, linked manuals, declarations and certificates. Useful queries combine the local product name with `"TÜV Rheinland" "0001"`, `"Zertifikat" "Genehmigungsinhaber"` or `"Certificate of Conformity" "Report No."`. Follow the actual product and download links. For a supplier range page, require an active document in the product presentation. A navigation link to a corporate page has no weight for the individual item. Keep a search excerpt only as a lead.
2. **Preserve each source.** Keep the requested and final URLs, time in UTC, source bytes, SHA-256, page or panel, displayed label, model and context. Distinguish a product-specific link from a shared gallery. Ignore redirects to unrelated profiles. Compare any selectable PDF text with the rendered page, especially after redaction or translation.
3. **Read the face.** [Extract candidates](REPRODUCE.md#3-generate-candidates-from-your-own-files) from OCR or visible text. Check the original image, especially letters, 0/O and 1/I. Transcribe the issuer, mark, printed prefix, digits, suffix and revision separately. Keep secondary report, order, issue, expiry, holder, factory, scope, model and rating fields separate. Leave unreadable information blank.
4. **Verify the right credential.** A mark ID can refer to multiple documents, as [Rheinland explains](https://tuv.com/gb-en/consumer-products-retail/product-categories/certipedia-information-page). Try the full printed reference in [Certipedia](https://www.certipedia.com/) or [TÜV SÜD’s explorer](https://www.tuvsud.com/en-us/customer-hub/ps-cert/). Record the returned fields and date, including former or invalid entries. [TÜV SÜD gives a field comparison guide](https://www.tuvsud.com/en-gb/resource/certificate-finder/certificates-with-qr-code).
5. **Challenge the match.** Compare full, base and changed-suffix searches and language views where available. In the [earlier sample](EXPANDED.md), changing `0001` to `0002` returned identical bytes for each of three records. This supports a prefix and eight-digit comparison only. Where the prefix differs, the digits have no evidentiary value for that issuer comparison. A separately printed licence has to pass its own check.
6. **Find a competing explanation.** Search the exact report, model, holder and product for a second copy, an annex, a replacement number or an amendment. Check for distribution codes, name changes, rebranding, related companies and [certification of a component](COMPONENTS.md). A seller can be different from the holder. A right answer on one model cannot be transferred to the whole catalogue.
7. **Look for prior warnings separately.** Search the full number, distinctive digit blocks, report, holder, model and variants within each [published warning view](../data/warning-views.csv) and relevant authority notices. Inspect every hit in context. Record which variant was described and what the alert actually said.
8. **Group before counting.** Count one underlying document issue per family, then take the union of final product or range URLs. Merge translations, image resizes, co-issued references used for one claim and reposts. Keep independent registrations with different reports separate even when two documents use the same retail code list. Assign the highest applicable label once.

### A file can change without changing the document

I checked [eight more pairs of commercial images](../data/reuse-checks.csv) from two sets of supplier sites. None had matching file hashes. Three pairs had identical decoded pixels, including transparency. Two differed on just 88 out of 480,000 pixels, by at most one level on an 8-bit channel. The five retained the same holder, product and date on both sites. The other three paired a thumbnail with a larger copy, so a direct pixel comparison was inappropriate. Their older company wording also needs care.

These eight pairs are outside the 27 findings. Shared image data can reflect a common supplier. Counting a changed file as a changed certificate would overstate the evidence. Even small differences require reading the fields, since changing a single digit can matter. See the [image comparison commands](REPRODUCE.md#compare-decoded-images).

## Decision rules

[screen.py](../tools/screen.py) implements the order below. A reviewer supplies the observations. OCR can suggest a number, but cannot resolve an amendment or determine intent.

| Gate | Required observations |
|---|---|
| Set aside | Unreadable material, a supported component explanation or a resolved discrepancy. No label for expiry, a missed search, a shared template, a different seller or a hidden name alone. |
| Likely fraud, paired copies | A scan or annex with matching issuer prefix and number. Two conflicting copies share the full printed reference, report, date and specific technical details. The holder or product changes. The register supports one copy. |
| Likely fraud, circumstantial | A matching issuer prefix and number, **both** holder and incompatible product, plus a separate document tied to another entry with the same specific variants and a local image anomaly near the disputed field. Publish the result without this route, too. |
| Suspicious, document | A holder, product or model discrepancy at the supported level. Independently, a separately verified licence conflict or contradictory operative directive statements can qualify even where the main prefix fails. |
| Suspicious, claim | A product-linked statement or file disagrees on model, rated load or capacity. Allow for a legitimate sales-code mapping and for other approvals. |

A report is a separate document type. T26 requires the exact same report reference on two dated files, conflicting clients and models, and one report tied by an order number to an issuer entry through a certificate letter. The register does not authenticate either report. A warning about another report in the family is insufficient.

A plausible sales-code mapping or other approval rules out promotion to the upper tier in this screen. A hidden holder cannot support a holder mismatch. A mixed document can list several standards. Only a contradiction between the heading and the actual statement for a single scope counts here. X01 explains the transition and is excluded. X02 and X03 share a form and have mismatched prefixes. Their similarity alone is insufficient.

For the lighting and refrigerator comparisons, the older texts apply to different subjects. [Directive 2014/30/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0030) concerns electromagnetic compatibility and succeeded 2004/108/EC. [Directive 2014/35/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0035) concerns low voltage and succeeded 2006/95/EC. Both repeals took effect on 20 April 2016. A date by itself does not resolve transitional coverage.

### Stress tests

| Rule | Likely fraud | Suspicious | Distinct URLs |
|---|---:|---:|---:|
| As published | 4 | 23 | 258 |
| Require issuer-supported paired copies | 3 | 24 | 258 |
| Set aside the six sales-code-only groups | 4 | 17 | 225 |
| Both restrictions | 3 | 18 | 225 |

T14 and T27 remain under both restrictions because the issues concern specific load ratings. T27 compares the printed model list with the issuer record. The scan is historical and its expiry plays no role in the decision. The six sales-code questions cluster around related products and portals. Neither rule provides a measured false-positive rate. The screen was developed using the earlier set and public examples, with one new holder lead already known. Additional model, capacity, report and sales-code distinctions were added during review. There is no independent labelled holdout or probability calibration.

## What was counted

- **Earlier cohort.** Four deliberately selected Ecer profiles supplied 194 distinct final product URLs. The earlier criterion counted 106 pages with three same-prefix conflicts. The broader screen retains 158. The 52 extra URLs come from six pages linking a separate licence problem and 46 pages linking the refrigerator family. The 106 are included in the 158.
- **New discoveries.** 100 additional final URLs have retained evidence. Thirty come from another Ecer gallery, 13 from Made-in-China, eight from supplier range pages, 40 from Mexican distributor pages, seven from German product pages and two from inverter pages. The extra set contains selected matches only. It has no sampling denominator.
- **Overlap.** Summing the case rows yields 318 appearances. The same page can carry several issues. Combining the page patterns gives 258 unique URLs. Two supplier pages carry both labels, so 80 + 180 − 2 = 258. URLs are neither independent sellers nor sales.

A group can span several registries or claims. Conversely, the same shop may host separate reports. Historic notices, reports already flagged by an issuer and files without an active product connection stay outside these totals. A second panel in one small gallery image may show a number previously mentioned by a regulator. Its fine print is too soft to tie it to the warned version. It contributes no extra finding.

## What readers can reproduce

Run from the root with Python 3.10 or later.

```sh
python3 tools/compare_pairs.py
python3 tools/screen.py --summary
python3 tools/screen.py
python3 tools/check_history.py
python3 -m unittest discover -s tests
```

The [pair table](../data/pairs.csv) preserves field equality with local labels. Within a group, identical codes in one column mean the original values agreed. Labels reset for each group. A blank is unknown. The display and comparison columns use the printed version. The register can leave that version unspecified. T01 compares **different** references, so the pair check rejects it. For your own data, copy that CSV, use consistent transcriptions and supply the path to `python3 tools/compare_pairs.py my-pairs.csv`. Check each resulting lead against the source before applying a tier.

The [decisions](../data/screen.csv), [earlier page groups](../data/followup-pages.csv) and [additional page groups](../data/screen-pages.csv) reproduce labels, deduplication and sensitivity to the rules. Start with [all 27 case files](../README.md#all-27-cases) to compare the actual source images, documents and register extracts. The [archive](../evidence/README.md) records which files were rendered or transcribed. No public lookup can by itself authenticate a disputed version.

Across six overlapping [issuer views](../data/warning-views.csv) captured on 27 December 2026, 494 distinct normalised terms were checked, including comparison and excluded material. No exact warning for a retained version was identified. Name and model fragments led to a real warning on a **different** inverter report. Other matches included a geographic name and a string crossing a word boundary in a footwear entry. A regulator search also found an overlap on an excluded panel. [Rheinland describes the limits of its list](https://tuv.com/us-en/warning-list). A search miss cannot establish novelty, lack of awareness or approval. [Three historical regulator notices](WARNING-SEARCH.md) explicitly report issuer confirmation despite missing search terms.

[Back to the results](../README.md) · [Data dictionary](DATA.md) · [Corrections](../CONTRIBUTING.md)
