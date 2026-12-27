# Five falsified copies identified by regulators

**National authorities describe the copies below as falsified.** The distinguishing fields matter. The same number may appear on a legitimate document for a genuine holder. None of these five is a new finding about a marketplace seller.

On 27 December 2026 the specified number fragments did not appear in the public warning material checked for the corresponding issuer. **Whether TÜV already knew about these cases is unknown.** Selection deliberately focused on missing number matches. There is no estimate of warning-list coverage.

## How to distinguish the copies

Each link opens the authority notice. Dates are issue → expiry, as reported by the authority. They describe the documents at issue and make no statement about a product's current market status.

| Reference and use | Copy the authority flagged | Original identified by the authority |
|---|---|---|
| N1 · [HD 60117242 0001](https://www.aemps.gob.es/informa/notasinformativas/productossanitarios/la-aemps-informa-sobre-la-deteccion-de-un-certificado-de-marcado-ce-falsificado-de-la-empresa-yiwu-qiaotie-e-commerce-co-ltd/) · Soft contact lenses | Different company printed as the manufacturer | [Gansu Constar](https://www.certipedia.com/certificates/60117242?locale=en) holds the historical record |
| N2 · [HD 60104799 0001](https://www.anm.ro/en/important-notification-18-06-2025-2/) · Ligation clips | 2023-02-02 → 2028-01-01 | 2015-11-02 → 2018-06-03 |
| N3 · [HD 60147882 0001](https://www.anm.ro/en/important-notification-17-06-2025/) · Thermometers and other devices | 2021-06-03 → 2025-06-21 | 2020-08-03 → 2024-05-26 |
| N4 · [DD 2100648-1](https://www.anm.ro/anunt-important-17-06-2025/) · Medical disposables | 2022-02-09 → 2025-06-05 | 2021-03-30 → 2024-05-26 |
| N5 · [G1 098883 0002 Rev. 02](https://www.anm.ro/en/important-notification-29-01-2026-2/) · Medical imaging systems | 2024-06-03 → 2026-06-02 | 2019-09-03 → 2024-05-26 |

N1–N4 concern TÜV Rheinland. N5 concerns TÜV SÜD. The first notice is from Spain's AEMPS. The others are from Romania's medical-device authority. N4 is in Romanian. The English URL for that date leads to N3, a different notice.

## Why the exact version matters

- **N1.** A marketplace CDN file surfaced with the same reference on a declaration. It named the holder identified by AEMPS as genuine. The search result was excluded. A [second notice](https://www.anm.ro/en/important-notification-12-04-2021/) uses a spelling variant of the name on the disputed copy.
- **N3.** The [full reference](https://www.certipedia.com/certificates/HD+60147882+0001?locale=en) showed a valid record. The [eight digits alone](https://www.certipedia.com/certificates/60147882?locale=en) showed an invalid record for the same holder. Three commercial hosts supplied identical PDFs bearing the original date pair. They are one example. The records do not establish which exact file an individual seller used.
- **N4.** A commercial scan also showed the original date pair. It was excluded. The [historical record](https://www.certipedia.com/certificates/DD+2100648-1?locale=en) names the original holder.

The public notices document particular copies. A warning cannot be transferred to every product or file bearing the identifier. A holder can be the victim of misuse.

## Three checks against false conclusions

These examples are outside the five above.

| Control | What happened | Lesson |
|---|---|---|
| K1 · [DD 60117657 0001](https://www.aemps.gob.es/informa/notasinformativas/productossanitarios/2018/ps-5-2018-ce-falso-autoclave/) | AEMPS says the notified body confirmed that the real certificate excluded the autoclave added to the copy. | A real holder and number can accompany a false scope. |
| K2 · [V1 084924 0004 Rev. 02](https://www.aemps.gob.es/informa/la-aemps-informa-sobre-la-deteccion-de-un-certificado-de-marcado-ce-falso-del-fabricante-hubei-meibao-biotechnology-co-ltd/) | AEMPS reports issuer confirmation of alteration. Page 2 of the [copy published by the regulator](https://www.aemps.gob.es/informa/notasInformativas/productosSanitarios/marcadoCEFalso/2026/docs/certificado_F_V1_084924_0004_Rev_02.pdf#page=2) shows 0004 and expiry in 2025. The original shows 0002 Rev. 01 and expiry in 2023. | Both K1 and K2 lack a number match in the views checked, despite documented issuer awareness. |
| K3 · [G2 072857 0013 Rev. 00](https://www.anm.ro/en/important-notification-30-03-2023/) | The TÜV SÜD list contains the same named party and product description with an unavailable number. | Search for names and products before treating an absent number as an absent warning. |

For K2, a [Romanian notice](https://www.anm.ro/en/important-notification-29-01-2026/) prints a different sequence in the warning. The Spanish PDF and the AEMPS comparison table determine the reading above. No claim is made that the two warnings describe the identical file.

## How the check works

The [authority data](../data/authority-notices.csv) preserve the full reference, date, source URL and SHA-256 of each captured notice. The `probe` is the numeric portion scanned as text. Read it as a string to preserve leading zeroes. The [view ledger](../data/warning-views.csv) gives the observed sources and sizes.

- For Rheinland, five tables were checked in [English](https://tuv.com/de-en/warning-list), [US English](https://tuv.com/us-en/warning-list), [German](https://tuv.com/de-de/warnliste), [legacy German](https://origin.tuv.com/germany/de/warnliste/) and the [Chinese interface](https://certification.tuv.com/cn-zh/jing-gao-lie-biao). Their rows overlap. The Chinese interface includes German text. The issuer expressly limits completeness.
- For SÜD, 6,637 numbered lines of [German public-list text](https://www.tuvsud.com/de-de/dienstleistungen/produktpruefung-und-produktzertifizierung/zertifikatsdatenbank/tuev-sued-pruefzeichen/liste-gefaelschter-zertifikate) were searched. The digest covers the saved JSON of indexed text. A separate spot check of the [Austrian view](https://www.tuvsud.com/de-at/dienstleistungen/produktpruefung-und-produktzertifizierung/zertifikatsdatenbank/tuev-sued-pruefzeichen/liste-gefaelschter-zertifikate) gave the same results for N5, K2 and K3.
- The script decodes HTML entities, uppercases text and retains A–Z and digits. It searches within each row or text line. Two known number fragments must be present in each view. Name, product and date comparisons were also reviewed manually. The script does not judge a document.
- Entries without numbers, split text, image-only records, redirects, multilingual variants, older notices, private reports and later changes can all escape this check. A zero is a search result only.

```sh
python3 tools/check_notices.py
# For reviewers with the restricted captures
python3 tools/check_notices.py --snapshots /path/to/snapshots
```

The first command checks metadata only. The optional replay requires byte-identical copies of the eight authority pages and six view files. They are named for the first column with `.html.txt` appended, except for `SUD-DE.json`. The repository excludes captured site bodies and product imagery. The [marketplace follow-up](EXPANDED.md) is a separate investigation.
