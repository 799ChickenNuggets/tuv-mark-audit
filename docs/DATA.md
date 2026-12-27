# Data dictionary

Read every number as a string, especially `0001` and leading-zero holder numbers. CSV is UTF-8 with a header. Times use UTC. Identifiers are local to the individual study. No entry establishes a seller's intent.

## Follow-up and public verification examples

| File | One row per | Join or purpose |
|---|---|---|
| [followup-documents.csv](../data/followup-documents.csv) | Reviewed image, 12 | Local document, profile and shared-number codes. The prefix comparison is against the returned record. |
| [followup-pages.csv](../data/followup-pages.csv) | Distinct pattern, 10 | Profile, space-separated image codes, subset also present in body text and weight in product pages. Use a union when counting overlaps. |
| [component-examples.csv](../data/component-examples.csv) | Separate [commercial PDF](COMPONENTS.md), 5 | Manual or document bundle, host, PDF page, repeated fields, URL, time and file digest. No overlap is assumed with the Ecer page counts. |
| [authority-notices.csv](../data/authority-notices.csv) | Selected public notice, 8 | Five authority findings and three separate checks. The probe preserves leading zeroes. The URL points to the notice. |
| [warning-views.csv](../data/warning-views.csv) | Selected view, 6 | Issuer, language, capture information and units in rows or text lines. The rows overlap. SÜD has a capture day only. |

[Follow-up method](EXPANDED.md) · [Notice selection and source limits](AUTHORITY-NOTICES.md)

## Original artwork study

| File | One row per | Join or purpose |
|---|---|---|
| [listings.csv](../data/listings.csv) | Listing ID, 30 | Case code and category, status, tag, image ID, capture times and SHA-256 hashes for EN, DE and image |
| [graphics.csv](../data/graphics.csv) | Distinct byte stream, 7 | Graphic ID, SHA-256, byte count, width, height, representative case, number of listings |
| [regions.csv](../data/regions.csv) | Selected field on a graphic, 13 | Graphic + ref, location, reading strength, tight and context boxes |
| [references.csv](../data/references.csv) | Distinct document reference, 9 | Base, sheet if applicable, subject, verification, source IDs, qualifications |
| [appearances.csv](../data/appearances.csv) | Case and depicted reference, 54 | Expansion of listings × regions by graphic |
| [records.csv](../data/records.csv) | Issuer record or scope page, 11 | Models, holder, type, issue or displayed date, status, URL. Includes separate controls |
| [sources.csv](../data/sources.csv) | Selected source, 22 | Source ID, role, URL, timestamp and hash of response or local note |
| [S01.json](../data/S01.json) | Transcription | Interactive TÜV SÜD search result. Its digest covers this JSON, not an issuer response |
| [examples.csv](../data/examples.csv) | Public comparison, 6 | EN, DE and image URLs, zero-based position and expected image hash |
| [ocr_baseline.csv](../data/ocr_baseline.csv) | Selected field, 13 | Raw output of two fixed line recognizers. Empty means no text |

## Join logic

```text
listing.case  ──→ listing.graphic  ──→ regions.ref  ──→ references.source_ids
       └────────── appearances ─────────┘                    └──→ records.source
```

Image positions are pixels from the top left of an upright raster. The tight rectangle covers columns `[x, x+w)` and rows `[y, y+h)`. The context rectangle has the same convention and includes nearby labels. In I06 and I07 the tight box focuses on the base. The sheet is beside it in the wider context. A position names the document within a collage.

## Labels

| Field | Values | Interpretation |
|---|---|---|
| group | P, D, Y, L | Chargers/adapters, marine/lifting, lashing belts, ladders/scaffold |
| status | inquiry_no_banner, no_longer_promoted | Page observations only |
| reading | clear, assisted | Legibility and use of external context |
| verification | registered_base, image_only | Public base found or historical image reading alone |
| tag | priority, background | Question for the issuer, or related historical page |
| tag | cross_category, category_context | D graphic on another type of product, or in a related product family |
| tag | near_match, broad_family | Plausible punctuation variant, or missing exact variant |
| tag | supported_elsewhere, corporate_context | Separate model support, or general company art |

R01–R09 are Certipedia references. R06a and R06b are two scope pages of one base. S01 is separate from the historical SÜD references. W01–W03 are renderings of one warning list, not three confirmations. M01–M03 are manufacturer sources. V01–V05 are reporting, legal and explanatory sources.

The private package also has S02, a transcription of four follow-up searches. No alternate holder is associated with a marketplace listing based only on a shared model string.
