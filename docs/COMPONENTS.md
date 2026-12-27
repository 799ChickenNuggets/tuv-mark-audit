# Why a power supply certificate appears in bed manuals

**Four different bed manuals show the same TÜV Rheinland power-supply reference.** One additional four-page bundle shows it too. This is a useful example of how component paperwork can turn up in an unexpected product category.

## Check the pages

Open page 1 of each manual to see the furniture, then follow the page links below. The numbers are PDF page positions, starting at 1. Some viewers ignore the page fragment.

| PDF host | Where to find the image | Additional context |
|---|---|---|
| C01 · Amazon | [Page 16 of 18](https://m.media-amazon.com/images/I/C1hLBkYo7BL.pdf#page=16) · lower left | Page 18 describes an AC/DC adapter. |
| C02 · Kaufland | [Page 12 of 12](https://media.cdn.kaufland.de/regulatory/product_manual/original/0c933c9d4d8d8dd9b8ad34b012a8ec9e.pdf#page=12) · upper right | Pages 8–9 discuss USB and lighting. |
| C03 · OTTO | [Page 18 of 22](https://d.otto.de/files/7f41d7fb-3b34-4d85-9e30-accd8d56fe9a.pdf#page=18) · full page | Pages 16 and 20 refer to a light strip and an adapter. |
| C04 · OTTO | [Page 21 of 21](https://d.otto.de/files/153f8704-fad4-4800-a7f9-6fab392dc779.pdf#page=21) · full page | Page 17 discusses light controls. |
| C05 · OTTO | [Page 4 of 4](https://d.otto.de/files/7a53e438-7880-401a-bb16-afdb4f5081d6.pdf#page=4) · full page | Separate bundle. A printed 21/21 survives inside this file. No furniture model was inferred. |

Each image reads `AN 50489215 0001` with report `60387434 001` and date 25 January 2021. These are five different PDF files. The layout, size and colour vary. OCR and visual review were used to check the repeated fields.

The [Certipedia entry](https://www.certipedia.com/certificates/50489215?locale=en) for that base covers BYX2 and BYX3 adapter families and shows the same issue date. It displayed **no longer valid** on 27 December 2026. A [full search](https://www.certipedia.com/search/matching_product_certificates?locale=en&q=AN%2050489215%200001) led to that same base record. It did not independently verify the report or final four digits.

### What follows from this

An adapter could power a bed’s lighting or USB features. Its certificate does not certify the bed frame. The manuals do not establish which adapter was shipped, who uploaded a given file, whether a scan is authentic or whether the document was valid at the time of sale. No allegation of misuse is made.

These examples came from a separate targeted search of retail and trade document hosts. Of 41 PDF links attempted, 36 usable files were preserved and 98 selected pages went through OCR. Five attempts produced no usable PDF. These search results are separate from both marketplace page counts and known falsifications. Document-host URLs alone do not establish an active sale.

## Verify the files

The [five-row ledger](../data/component-examples.csv) includes URLs, times, PDF page numbers and SHA-256 digests. [Open all five saved PDFs](../evidence/earlier.md#the-adapter-in-the-bed-manuals). The archive checker verifies them against those hashes.

```sh
python3 tools/check_components.py
# Optional, with copies saved as C01.pdf through C05.pdf
python3 tools/check_components.py --pdfs /path/to/copies
```

The first command checks the metadata only. The second requires byte-identical PDFs. Changed hosting, a replacement file or a failed download says nothing by itself about the historical content.
