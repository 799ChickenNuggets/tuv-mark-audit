# Data dictionary

Read every number as a string, especially `0001` and leading-zero holder numbers. CSV is UTF-8 with a header. Times use UTC. Identifiers are local to the individual study. No entry establishes a seller's intent.

## Source archive

| File | One row per | What to use it for |
|---|---|---|
| [index.csv](../evidence/index.csv) | Source receipt | Collection, reference, source URL, capture time, source hash and path under `evidence/`. The same bytes can occur at several URLs. |
| [manifest.csv](../evidence/manifest.csv) | Distinct captured source | Join `source_sha256` to an original receipt. `saved_sha256`, `bytes`, `format` and `note` describe the archived version. |
| [pages.csv](../evidence/pages.csv) | Commercial page URL | Space-separated case IDs identify overlapping page sets. File paths are relative to `evidence/`. |
| [page-links.csv](../evidence/page-links.csv) | Evidence on a page for a case | Join `page_sha256` to the page source and `document_sha256` to the manifest. The two T19 rows instead contain the reference printed on the page. |
| [case-references.csv](../data/case-references.csv) | Reading from a commercial document or model | The printed reference, linked field, location and level of register support. Some cases involve multiple sheets. This table is separate from the historical reference set. |
| [case-sources.csv](../data/case-sources.csv) | Principal source for a case | 80 live URLs paired with saved paths relative to the repository, both hashes, time, type and where to look. |
| [lookups.csv](../evidence/warnings/lookups.csv) | Search and view | Normalized term and one-based positions. An empty positions field is a miss. `ref` is populated for historical and earlier authority examples. |
| [reuse-sources.csv](../data/reuse-sources.csv) | Comparison pair | Two repository-relative file paths and their hashes. Join by `pair` to `reuse-checks.csv`. |

## Two-category review

| File | One row per | What to use it for |
|---|---|---|
| [screen.csv](../data/screen.csv) | Document group | 27 retained cases and three exclusions. The tool derives the labels from coded observations. |
| [screen-pages.csv](../data/screen-pages.csv) | Additional URL pattern | Each weighted row lists all reviewed groups on those pages. Combine with the earlier page table through `prior_images`. |
| [reuse-checks.csv](../data/reuse-checks.csv) | Cross-site image pair | Eight additional comparisons, excluded from the findings. Records whether the hashes agree, dimensions, number of pixels with any differing channel and maximum difference on a 0–255 scale. Blank pixel fields mean different dimensions. |
| [pairs.csv](../data/pairs.csv) | Side of a comparison | Four groups with a displayed file, comparison and register. See [field coding](SCREENING.md#what-readers-can-reproduce). |
| [historical-references.csv](../data/historical-references.csv) | Official reference group | H001–H124. Join by `family_id` to the [source and image tables](HISTORY.md#tables-and-reproducibility). |
| [example-copies.csv](../data/example-copies.csv) | File and page | Five sources for H057 and H095, including two warning attachments. A blank page means a standalone image. Filenames are deterministic local names. The three commercial files are outside the historical body count. |
| [registry-checks.csv](../data/registry-checks.csv) | Product register query | 37 checks on the 29 Rheinland groups in [the warning search subset](WARNING-SEARCH.md). Join by `family_id`. A query may return only the base or an unrelated prefix. Status is as displayed at capture. These responses are separate from the 193 authority bodies. |

`issuer_link` describes the evidentiary link. A `version` includes the stated revision. A `base` matches the prefix and number only. A `digits` result cannot support an issuer match. A `linked_order` joins a report to an order through a separate certificate letter. An associated licence is checked independently. The [screening rules](SCREENING.md#decision-rules) give the conditions for each category.

The `channel` field identifies the discovery stream. Product sites include manufacturer and distribution pages. The `evidence` field distinguishes images and annexes from claims in a declaration, sales sheet, download or test report. `observations` and `prior_images` are space-separated sets. A blank image set denotes additional material. `question` states the unresolved issue or the reason for setting it aside.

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
| [sources.csv](../data/sources.csv) | Selected source, 20 | Source ID, role, URL, timestamp and hash of response or local note |
| [S01.json](../data/S01.json) | Transcription | Interactive TÜV SÜD search result. Its digest covers this JSON transcription |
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

R01–R09 are Certipedia references. R06a and R06b are two pages of one record. S01 is a separate, later entry. A shared model string alone cannot establish that two holders are related. W01–W03 are different views of the same warning list. M01–M03 are manufacturer sources. V01, V04 and V05 link to guidance from the association and issuer.

[Back to the investigation](../README.md) · [Reproduce the checks](REPRODUCE.md)
