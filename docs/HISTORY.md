# When a genuine number appears on a falsified document

**[31 cases with a reported original](COMPARISONS.md)** sit within 124 additional groups identified by regulators in Spain and Romania. They are historical examples. They do not count toward the [commercial screen](SCREENING.md) and do not establish how often fraud occurs.

[Saved notices and scans for all 124 groups](../evidence/history.md) · [Searchable warning rows](../evidence/warnings/README.md)

## Four examples you can inspect

### H057 · Face masks added to a medical certificate

1. Read the [Balearic health authority notice](https://www.caib.es/sites/productessanitaris/ca/d/alerta_ps-613_2020/). It says the genuine scope did not include face masks.
2. Compare the three attachments below. All show `DD 60132306 0001`, report `15096329 002` and 11 September 2018. Look below the short product list for the paragraph about maintaining sterile conditions.

| File | Line after infusion spikes | What to check |
|---|---|---|
| [Circulated alert, PDF page 2](https://www.micof.es/bd/archivos/archivo17140.pdf#page=2) | **Face masks** | An extra line appears before oral syringes. |
| [Manufacturer’s image](https://www.eyoung.cc/uploadfiles/128.1.164.122/webid1105/uploadimage/202303/2361679909929734.jpg) | Oral syringes | The first of the three syringe images on the [company page](https://www.eyoung.cc/aboutus.html) identifies the same manufacturer as the alert attachment. |
| [Another commercial PDF, page 12](https://www.asiandragonintl.com/inventory/other/2022/dragon-144026A.pdf#page=12) | Oral syringes | The name is concealed on this copy. |

The authority establishes the scope change. The two commercial copies illustrate the difference. Their origin has not been independently authenticated and the comparison does not implicate the hosts.

### H095 · A different manufacturer on the same number

Start with [La Rioja’s notice, page 12](https://www.riojasalud.es/files/content/servicios/farmacia/info-general/notas-alertas/2020/ALERTAS%20PRODUCTOS%20SANITARIOS%20N%C2%BA%20392-400-2020%2C%20PRODUCTOS%20SANITARIOS%20RELACIONADOS%20CON%20EL%20COVID-19%2C%20DETECTADOS%20EN%20EL%20MERCADO%20%28INCUMPLIMIENTO%20REGULACI%C3%93N%29.pdf#page=12) and turn to **page 13**. Compare that scan with [the image](https://www.xttongda.com/uploads/20210628/c95b54f33647cd25cad4f42741c19d13.jpg) on the [registered holder’s website](https://www.xttongda.com/gywm.html).

| Field | Regulator’s example | Manufacturer-hosted copy |
|---|---|---|
| Registration and report | DD 60135422 0001 · 15083140 006 | Same |
| Issue and expiry dates | 16 July 2019 · 16 January 2024 | Same |
| Previous approval | DD 60102531 0001 | Same |
| Manufacturer address | South Africa | China |
| Extra CE number line before expiry | Present | Absent |

[Romania’s notice](https://www.anm.ro/anunt-important-03-07-2020/) identifies the disputed version. The holder in the [Certipedia entry](https://www.certipedia.com/certificates/DD+60135422+0001?locale=en) agrees with the commercial image. That record now displays an invalid status. The holder field is the relevant historical comparison. The earlier approval number also appears in H114. Its presence in the replacement field adds no second case here.

This independently located comparison is separate from the 31 cases where a regulator itself identified the original. Neither commercial example establishes who made the disputed copy or whether it is still circulating.

### Check the five source files

The [source receipts](../data/example-copies.csv) record page numbers, filenames and hashes. The first command checks the five [archived files](../evidence/examples) offline. The optional second command fetches fresh copies into a different folder and checks each SHA-256 before saving. Add `--case H057` or `--case H095` to check one example.

```sh
python3 tools/check_copies.py --files evidence/examples
# Optional live comparison
python3 tools/check_copies.py --fetch ../comparison-files
```

The script checks file identity. The field readings are manual. If a link changes, a mismatch requires a fresh inspection.

### H031 · Different equipment, unchanged expiry

The [Romanian authority](https://www.anm.ro/en/important-notification-31-03-2023/) describes a credential for infusion and syringe pumps. The disputed version adds warming devices and changes the holder. Both versions have the same expiry date. An expiry-only review would miss the problem.

### H036 · What the PDF displays and what it stores

The [Spanish regulator’s attachment](https://alertasps.aemps.es/alertasps/documentos/105632) visibly lists audit report `98255964` and expiry `2022-09-13`. PDF text extraction also finds `71334592` and `2018-07-12`. Four pairs of fields share page regions with three white rectangles between older and later text operations. Those hidden fields do not establish what a genuine document said. The [offline verifier](../tools/check_h036.py) checks this particular file against a pinned digest.

The optional verifier uses pypdf and pypdfium2. It was tested with versions 6.21.4 and 5.13.0.

```sh
python3 tools/check_h036.py evidence/examples/H036.pdf
```

## What the archive contains

| Unit | Count | Interpretation |
|---|---:|---|
| Additional number groups | 124 | 94 attributed to TÜV SÜD and 30 to TÜV Rheinland |
| Explicit original comparisons | 31 | 27 SÜD and 4 Rheinland, all within the 124 |
| Numbered examples visible in a published attachment | 37 | 36 groups, including two distinct H050 versions |
| Unique captured bodies | 193 | Across the main evidence and attachments, deduplicated by SHA-256 |

## Selection and grouping

The search used the Romanian authority’s [English certificate notices](https://www.anm.ro/en/dispozitive-medicale/certificate-de-conformitate-ce-falsificate-copii-falsificate-ale-unor-certificate-de-conformitate-ce-emise-de-organisme-notificate/), [Romanian notices](https://www.anm.ro/dispozitive-medicale/certificate-de-conformitate-ce-falsificate-copii-falsificate-ale-unor-certificate-de-conformitate-ce-emise-de-organisme-notificate/) and [medical device archive](https://www.anm.ro/dispozitive-medicale/anunturi-importante-dispozitive-medicale/), plus targeted national and regional Spanish searches. Each retained reference has a captured regulator notice identifying a falsified document. Index-only leads, incomplete numbers and a report number without a legible certificate number stayed outside the count.

The [earlier N1–N5 and K1–K3 cases](AUTHORITY-NOTICES.md) were excluded, including matches on their shorter probes. Three built-in strings used to test the issuer-table parsers occur in this sample. They are H004, H031 and H051. Those known matches help check the parser. The sample cannot measure how complete the warnings are.

- Read reference and probe fields as text to preserve leading zeroes. The grouping key uppercases the reference, removes separators, a leading 0123/, O123/ or 0197/ and the terminal revision marker and digits. Other digits, prefixes and suffixes remain. Two alerts can share a key despite differences in holder, date, product or revision.
- The 31 same-number comparisons require a regulator to connect the disputed number to a real credential. H056 identifies the original by base number. H029 says the number belongs to another manufacturer, product and representative without naming those parties. H008 distinguishes a CE claim from an ISO 13485 credential. No holder substitution is established for H008.
- Of the remaining 93, the authorities give no equivalent original in 87 groups, identify a field or holder condition in three, and report nonissuance for the named manufacturer in two. One contrasts a valid certificate under a different number. A blank date or confirmation field means that no corresponding value is asserted in this table.
- Dates in the reference table can denote issuance or the start of validity depending on the notice. Image transcripts separate the date on the document from validity when legible. Differences between a notice and a particular image are preserved. The dates describe the historical documents only.

## Tables and reproducibility

| CSV | Purpose |
|---|---|
| [historical-references.csv](../data/historical-references.csv) | One main observation per group with grouped number, copy and original fields, source and warning-text results |
| [historical-sources.csv](../data/historical-sources.csv) | 185 main and related links to 178 distinct bodies. Earliest notice and additional-source fields in the reference table refer to these links only |
| [historical-scans.csv](../data/historical-scans.csv) | 11 examples reproduced in Balearic alerts, linked in the reference table’s scan_url column |
| [historical-attachments.csv](../data/historical-attachments.csv) | Four more examples. Spain’s AEMPS hosts one and professional bodies relay three AEMPS alerts |
| [historical-regional-scans.csv](../data/historical-regional-scans.csv) | 22 examples in 21 other groups from the government of La Rioja. The notice and image can be separate PDFs. Regional dates are dates of the regional notice or bundle |

The first page of each distinct example is given using the PDF viewer’s page number. Use all three image tables to find examples. A blank scan_url in the main table does not rule out a separately linked image. H050 has differently named manufacturers on pages 15 and 27 of the August 2020 regional bundle. For H058, the regional example is a different variant from the one involved in the address comparison. Do not join versions on number alone.

The six saved issuer views were parsed with the same code used for N1–N5 and K1–K3. The search tests substring presence within each normalized row or text line for the relevant issuer. Of 124 groups, 88 had a key match, two had only the shorter number fragment and 34 had neither. The 31 original comparisons include 28 key matches and three without a fragment match. A match can concern another version. A missing fragment can reflect an omitted number, image-only text, a split line or a different public view.

[Browse all 34 misses](WARNING-SEARCH.md). Three notices expressly mention issuer confirmation. The separate register checks distinguish full references from base records and unrelated prefixes. No missing key establishes that a case was new to TÜV.

Run the archive and metadata checks from the repository root.

```sh
python3 tools/check_evidence.py
python3 tools/check_history.py
python3 tools/comparisons.py --check
```

With identical local captures, the optional replay verifies the six issuer views and searches both the key and the fragment. Put all authority files in one directory. They are matched by digest, so names can vary. Metadata and hashes cannot establish semantic accuracy. Follow the page links to review the individual judgments.

```sh
python3 tools/check_history.py --snapshots /path/to/issuer-views --authorities /path/to/authority-bodies
```


[Back to the results](../README.md) · [Data dictionary](DATA.md) · [Earlier notices](AUTHORITY-NOTICES.md)
