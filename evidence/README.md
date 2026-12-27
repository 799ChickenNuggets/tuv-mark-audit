# Saved evidence · 27 December 2026

**1,414 distinct source records** are preserved here. Each has a copy, extract or transcription and a SHA-256 entry in the [manifest](manifest.csv). Start with a case below. You can inspect the evidence without reopening the original website.

| Question | Where to look |
|---|---|
| Which two words were added? | [Manufacturer image](examples/H057-manufacturer.jpg) · [Second copy, p. 12](examples/H057-comparison.pdf#page=12) · [Circulated copy, p. 2](examples/H057-alert.pdf#page=2) · [Authority notice](authorities/3bbfc03f194d9ec8.pdf) |
| What did the regulator say in each case? | [124 historical references and saved notices](history.md), starting with the 34 warning searches that missed |
| What happened to the manufacturer’s name? | [H095 alert, p. 13](examples/H095-alert.pdf#page=13) · [Manufacturer image](examples/H095-manufacturer.jpg) |
| How can I inspect the original PDF layers for H036? | [Authority PDF](examples/H036.pdf) · [Verification steps](../docs/HISTORY.md#h036--what-the-pdf-displays-and-what-it-stores) |
| What stood out on commercial pages? | [All 27 cases](../README.md#all-27-cases) · [Chain block](cases/T09/README.md) · [Round sling](cases/T23/README.md) · [Cable ties](cases/T08/README.md) · [Solar heater](cases/T01/README.md) |
| Where did each document appear? | [258 page URLs](pages.csv) · [Page-to-file links](page-links.csv) · [80 principal sources](../data/case-sources.csv) · [Numbers and reports](../data/case-references.csv) |
| What came before the 27 cases? | [Earlier studies and comparison files](earlier.md) |
| Can I repeat the warning searches? | [Six saved views](warnings/README.md) · [Search terms and hit positions](warnings/lookups.csv) |

## What survives if a link breaks

| Saved form | Count | Contents and limits |
|---|---:|---|
| Original | 307 | 161 PDFs and 146 images. The saved bytes match the source hash. |
| Web extract | 1,078 | Selected public text, titles, register fields and relevant filenames where available. Scripts, forms, cookies and much of the surrounding page are excluded. The extract cannot reproduce the original layout. |
| Flattened PDF | 15 | Rendered pages. Where applicable, these preserve visible masking, omit unrelated payment or contact details, or exclude an embedded attachment. The manifest identifies each change. |
| Page extract | 5 | Relevant pages in order. The manifest lists the original page numbers. |
| Field extract | 1 | Selected fields from a supporting declaration marked confidential in H043. The public regulator notice is included separately. |
| Warning rows | 6 | Filtered lists in the original order, with unrelated contact and address data removed. All 3,493 recorded searches produced the same positions before and after filtering. |
| Transcription | 2 | [T16](cases/T16/T16-B.json) and [S01](pilot/S01.json) are observations from interactive searches. No response files or screenshots were captured. |

For the 27 commercial cases, the 80 principal sources comprise 37 original files, seven rendered PDFs, 35 web extracts and one transcription. The [T11](cases/T11/README.md) and [T12](cases/T12/README.md) files include separate observations on the original layers. Repeating that part of the inspection requires the matching source PDF.

All measurements here describe captured material. A document can appear in the same catalogue as a product without covering it. A page may mention a filename only in inactive markup. Register fields, warning lists, galleries and live links may change. The classifications concern documents. An appearance in this archive implies no wrongdoing by a host, business, certificate holder or other party.

## Find a file by its source

1. Search [index.csv](index.csv) by URL, reference or source hash. Its 1,684 entries include repeated files from different sources or studies. The `file` column is relative to this folder.
2. Find that path in [manifest.csv](manifest.csv). The `source_sha256` field identifies the input. The `saved_sha256` and `bytes` fields describe the file you can open here. A hash can verify file identity. It cannot prove authenticity, authorship or capture time.
3. For an original, the two hashes agree. An extract has its own hash. Both hashes for a manual result refer to the transcription. File names shortened to 16 hexadecimal characters are labels only. Always compare the full digest.

The [page evidence](page-links.csv) covers all 318 case appearances on 258 distinct URLs. It records 412 filename matches and two product pages where the reference is printed in the text. One page can show several documents. A filename match identifies what the captured source mentions. It cannot establish that the visitor saw the document.

The T23 gallery uses a stable page link because the underlying image URL expires. The archived image preserves the captured bytes. One older comparison uses its host’s homepage in place of a download URL containing an access parameter. Those substitutions do not alter file hashes. For the indexed SÜD warning view only the capture date is available.

## Check the archive offline

Download the [repository ZIP](https://github.com/799ChickenNuggets/tuv-mark-audit/archive/refs/heads/main.zip), extract it and run these commands from its root using Python 3.10 or later.

```sh
python3 tools/check_evidence.py
python3 tools/check_copies.py --files evidence/examples
python3 tuv_audit.py verify --images evidence/pilot
```

The first command verifies the saved files against the manifest, checks the case and page totals, and reruns the recorded warning searches. The other two check the five historical comparison files and the seven pilot images. [Reproduction guide](../docs/REPRODUCE.md) · [Rights](../NOTICE.md) · [Corrections](../CONTRIBUTING.md)
