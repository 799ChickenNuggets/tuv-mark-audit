**I had too many tokens #1** · 27 December 2026

# The TÜV certificate with two extra words

I checked 124 numbers from documents that Spanish and Romanian health authorities had flagged as falsified. **I couldn’t find 34 of them in the public warning lists I searched.** One of those 34 shows why checking every digit can still miss the part that matters.

[The 34 searches](evidence/history.md#no-matching-fragment) · [All 27 commercial cases](#all-27-cases) · [Saved evidence](evidence/README.md) · [Reproduce the results](#reproduce-the-results)

## Read the line after “Infusion Spikes”

Three copies carry the same TÜV Rheinland reference, `DD 60132306 0001`. The test report number, `15096329 002`, matches too. All three are dated 11 September 2018.

Look for the paragraph about maintaining sterile conditions. Here’s what appears in the product list.

| Saved copy | Product list, in order |
|---|---|
| [Manufacturer’s image](evidence/examples/H057-manufacturer.jpg) | Infusion Spikes → Oral Syringes |
| [Second commercial copy, p. 12](evidence/examples/H057-comparison.pdf#page=12) | Infusion Spikes → Oral Syringes |
| [Copy in the health alert, p. 2](evidence/examples/H057-alert.pdf#page=2) | Infusion Spikes → **Face masks** → Oral Syringes |

The [Balearic health authority](evidence/authorities/3bbfc03f194d9ec8.pdf) says the genuine certificate didn’t cover masks. The two words added a product to the scope of the document. The surviving copies tell us what changed. They don’t tell us who changed it. [Live sources and comparison](docs/HISTORY.md#h057--face-masks-added-to-a-medical-certificate)

## What happens when you search a known fake?

I took one reference per group from the [regulator notices](evidence/history.md). I searched the public warning text of the issuer named on each copy, first for the number key with punctuation removed, then for a shorter string of digits.

| Issuer named on the copy | Numbers checked | Number key found | Short fragment only | Neither found |
|---|---:|---:|---:|---:|
| TÜV Rheinland | 30 | 1 | 0 | **29** |
| TÜV SÜD | 94 | 87 | 2 | **5** |
| **Total** | 124 | 88 | 2 | **34** |

The most revealing misses were [hot and cold packs and surgical supplies](evidence/authorities/d3049f771246205d.txt) and [pregnancy and ovulation tests](evidence/authorities/8f04695bae925fa3.txt). In both cases, Spain’s medicines agency says **TÜV Rheinland itself told the German health authorities** about the falsification. Someone checking the public warning lists by number could miss a case the issuer had already reported.

The five Rheinland views overlap. The SÜD view uses a different format. These are selected cases, and a search can miss an image, a split number or an entry published elsewhere. The figures don’t measure either issuer’s performance. [Search limits and all 34 misses](docs/WARNING-SEARCH.md)

### Would the certificate register catch it?

I checked the 29 Rheinland misses in Certipedia, a separate register of certificates. **Seven returned the full reference printed on the disputed copy.**

| What the register displayed on 27 December 2026 | Saved results |
|---|---|
| Valid Certificate · 3 | [H043 · DD 2183016-1](evidence/history-register/e322c144afa7299a.txt) · [H098 · HD 60130160 0001](evidence/history-register/59ac920ccfb57222.txt) · [H100 · DD 60139107 0001](evidence/history-register/c3706ce13a0145a8.txt) |
| Invalid Certificate · 4 | [H057 · DD 60132306 0001](evidence/history-register/eb7ecddff7454f57.txt) · [H095 · DD 60135422 0001](evidence/history-register/d1d058eb278599f0.txt) · [H099 · DD 60111758 0001](evidence/history-register/309442a8ba9fcac8.txt) · [H111 · DD 60131859 0001](evidence/history-register/1b198d5e9b38bd09.txt) |

The mask reference was one of the four marked invalid. The other 22 searches returned 11 base numbers, six different prefixes and five results with no usable match. A record’s status describes what the issuer has on file. Someone can copy a valid number onto a different document.

## From the register to the marketplace

I tried a different check on commercial pages. I read the small print in product pictures and PDFs and looked for copies where the numbers stayed the same while the product, holder or models changed.

In [one marketplace image](evidence/cases/T09/T09-A.webp), the document says **chain block**. In [a second image](evidence/cases/T09/T09-B.webp), it says **lifting sling**. The registration, report, date, holder and six model codes match. [The register lists the sling](evidence/cases/T09/T09-D.txt). An issuer’s amendment history could settle the discrepancy.

## All 27 cases

**None of these 27 commercial cases is confirmed counterfeit.** They are separate from the historical warnings. The labels describe the evidence in a document. They say nothing about who made it, a seller’s knowledge or the safety of a product.

- **Likely fraud · 4 cases.** Three have conflicting copies with the same reference and a register entry supporting one version. The solar heater is weaker. Its number leads to a hot tub, and the comparison heater carries a different number. Requiring two copies with the same reference changes the split to **3 likely and 24 suspicious**.
- **Suspicious · 23 cases.** Six involve models or capacity, six involve sales codes, five contain conflicting directive text, four raise holder questions, one involves a licence and one involves a report. A catalogue error, an earlier revision or a distributor’s model names could explain some of them.

**[258 distinct URLs](evidence/pages.csv)** appear across the two categories. There are 80 in the first and 180 in the second, with two in both. Several cases share one gallery. The heater alone appears on 71 pages. These are counts of pages in a targeted search, with no estimate of the share of sellers or products affected.

**Saved** opens the archived documents and the page list for that row. The other links open live sources. A register may show only the base number. A page may carry the same gallery as the rest of a product range.

| Case and product | Review | Pages | What changed or needs checking | Evidence |
|---|---|---:|---|---|
| T09 · **Chain hoist** | Likely fraud | 2 | One copy says chain block, another says lifting sling. The report, date, holder and six model codes match. The register lists the sling. Check for an amendment. | [**Saved**](evidence/cases/T09/README.md) · [Hoist](https://image.made-in-china.com/226f3j00hlCbTYzkItpi/Dhs-Electric-Chain-Hoist-Electric-Chain-Hoist-with-Trolley-2ton.webp) · [Sling](https://images.cnmqh.com/images/a10160/2-1-20260211082138.webp) · [Report cover](https://image.made-in-china.com/226f3j00LVikdnjRrcrW/100-Polyester-Material-Color-Code-10-Ton-Webbing-Hoist-Lifting-Belt-Sling-Wear-Resistant.webp) · [Register](https://www.certipedia.com/certificates/50333074?locale=en) |
| T23 · **Round sling** | Likely fraud | 2 | The same 15-digit serial, model, date and report appear under two different names and addresses. The register supports one holder. A reissue could explain the change. | [**Saved**](evidence/cases/T23/README.md) · [Copy A](https://ecdn6.globalso.com/upload/p/807/image_other/2024-01/659645393f0af13588.jpg) · [Copy B](https://www.feimatec-sling.com/#h.26b5adc17f0a82e9_0) · [Catalogue p. 30](https://file.globalso.com/file_manage/807/20240108/659b90e9bb53721741.pdf#page=30) · [Register](https://www.certipedia.com/certificates/50189678?locale=en) |
| T08 · **Cable ties** | Likely fraud | 5 | The licence holder and factory change between two annexes. The registration, report, revision and five technical rows agree. The register supports one holder. Verify both annexes. | [**Saved**](evidence/cases/T08/README.md) · [Annex A](https://www.difvan.com/wp-content/uploads/2026/08/REACH-Declaration-compressed.webp) · [Annex B](https://cabletiesmanufacturer.com/wp-content/uploads/2026/07/shangbo-uv-resistant-certificate.pdf#page=1) · [Register](https://www.certipedia.com/certificates/50557065?locale=en) |
| T01 · **Solar heater** | Likely fraud | 71 | The number points to a different company’s hot tub. A second heater scan shares the date and nine size options under another number. A possible edit below the holder is inconclusive. | [**Saved**](evidence/cases/T01/README.md) · [Heater](https://img1.ecerimg.com/4a/44/107d561c8bce/16358355_s-w800xh800.jpg) · [Spa record](https://www.certipedia.com/certificates/50313305?locale=en) · [Other heater](https://shopcdnpro.grainajz.com/category/421977/3046/28f5ec9f5d22d8e9f8838f393df06864/5-2.jpg) · [Heater record](https://www.certipedia.com/certificates/50313303?locale=en) |
| T02 · **High-bay light** | Suspicious | 29 | The heading mentions low voltage, the text electromagnetic compatibility. A later register entry names a different holder and an electric cooler. Check the original issue date. | [**Saved**](evidence/cases/T02/README.md) · [Scan](https://img1.ecerimg.com/84/81/d4a59f448666/31180123_s-w800xh800.jpg) · [Register](https://www.certipedia.com/certificates/50486725?locale=en) |
| T03 · **Floodlight** | Suspicious | 13 | The heading and text cover different electrical rules. The register lists another holder and lamps with built-in ballasts. An earlier revision might differ. | [**Saved**](evidence/cases/T03/README.md) · [Scan](https://img1.ecerimg.com/84/81/d4a59f448666/31180109_s-w800xh800.jpg) · [Register](https://www.certipedia.com/certificates/50392264?locale=en) |
| T04 · **High-bay light** | Suspicious | 29 | A second form cites the 2014 electromagnetic compatibility directive at the top and the 2004 version in the body. An old template could explain it. | [**Saved**](evidence/cases/T04/README.md) · [Scan](https://img1.ecerimg.com/84/81/d4a59f448666/31180115_s-w800xh800.jpg) |
| T05 · **Floodlight** | Suspicious | 13 | A second floodlight form makes the same switch from the 2014 directive to its 2004 predecessor. Check which text applied to this issue. | [**Saved**](evidence/cases/T05/README.md) · [Scan](https://img1.ecerimg.com/84/81/d4a59f448666/31180105_s-w800xh800.jpg) |
| T06 · **Sealed light** | Suspicious | 13 | A licence cited on the certificate leads to a different holder and model family. The products are related. Licensed production is possible. | [**Saved**](evidence/cases/T06/README.md) · [Scan](https://img1.ecerimg.com/84/81/d4a59f448666/31180098_s-w800xh800.jpg) · [Cited licence](https://www.certipedia.com/certificates/50333891?locale=en) |
| T07 · **Refrigerators** | Suspicious | 46 | Three sheets in one report family refer to electromagnetic compatibility in the heading and low voltage in the text. One shared template error could explain all three. | [**Saved**](evidence/cases/T07/README.md) · [Sheet 1](https://img1.ecerimg.com/b3/21/fbbfb1952762/22127247_s-w800xh800.jpg) · [Sheet 2](https://img1.ecerimg.com/b3/21/fbbfb1952762/22127377_s-w800xh800.jpg) · [Sheet 3](https://img1.ecerimg.com/b3/21/fbbfb1952762/22127487_s-w800xh800.jpg) |
| T10 · **Lever hoist** | Suspicious | 30 | The date and four sizes match the register. The holder differs from both the main record and a linked licence. Check the company’s name history. | [**Saved**](evidence/cases/T10/README.md) · [Scan](https://img1.ecerimg.com/f0/19/882a14ab6f2d/20135935_s-w800xh800.jpg) · [Register](https://www.certipedia.com/certificates/50265397?locale=en) · [Licence](https://www.certipedia.com/certificates/50236116?locale=en) |
| T11 · **Flat slings** | Suspicious | 5 | A PDF layer puts 19 sales codes over eight model identifiers matching the register. They could be distributor codes. The missing piece is the mapping. | [**Saved**](evidence/cases/T11/README.md) · [PDF pp. 1–2](https://www.hepsa.mx/image/catalog/pdf/eeb1c41bb9d5d7845190d04714e871ff-CTeslingaPlanaOjoAOjo-1.pdf#page=1) · [Record 1](https://www.certipedia.com/certificates/50484233?locale=en) · [Record 2](https://www.certipedia.com/certificates/50477665?locale=en) |
| T12 · **Flat slings** | Suspicious | 15 | A different PDF adds sales codes in a previously blank area. Two sites use the same material. Check the link between local codes and approved types. | [**Saved**](evidence/cases/T12/README.md) · [PDF pp. 1–2](https://www.hepsa.mx/image/catalog/pdf/9c1008d0db624c053c097f9f98840887-CTEslingaOjoAOjoC.pdf#page=1) · [Record 1](https://www.certipedia.com/certificates/50441636?locale=en) · [Record 2](https://www.certipedia.com/certificates/50445374?locale=en) |
| T13 · **Plate clamps** | Suspicious | 2 | Three local codes appear where the register lists nine models. The seller may carry only part of the range. | [**Saved**](evidence/cases/T13/README.md) · [PDF p. 1](https://www.hepsa.mx/image/catalog/pdf/d332c74ba513c36d54e1574d87572e91-CTPinzaParaLevantarPlacas.pdf#page=1) · [Register](https://www.certipedia.com/certificates/50208418?locale=en) |
| T14 · **10-tonne hoist** | Suspicious | 7 | One listing offers 10 tonnes. The linked paperwork stops at 5 tonnes and omits the sales code. The shop could have linked the wrong file. | [**Saved**](evidence/cases/T14/README.md) · [Offer](https://www.hepsa.mx/M-01400-GARRUCHA-CROMADA-MANUAL-WP-10-T-6-M-WESTON) · [Specs](https://www.hepsa.mx/image/catalog/pdf/a3c44429cf112fee369050519050ae9a-FTGarruchaCromadaManual.pdf#page=1) · [PDF pp. 2, 4](https://www.hepsa.mx/image/catalog/pdf/235427585a26774323fdba4db59526c6-CTGarruchaCromadaWestonPlus.pdf#page=2) · [Record 1](https://www.certipedia.com/certificates/50322594?locale=en) · [Record 2](https://www.certipedia.com/certificates/50322598?locale=en) |
| T15 · **Hand hoist** | Suspicious | 4 | The document gives sales codes that differ from the registered series. A distributor’s cross-reference could settle this. | [**Saved**](evidence/cases/T15/README.md) · [PDF p. 1](https://www.hepsa.mx/image/catalog/pdf/880a96778070840670718487611fd052-CTGarruchaManualC.pdf#page=1) · [Register](https://www.certipedia.com/certificates/50400384?locale=en) |
| T16 · **Hand hoist** | Suspicious | 5 | The file lists 21 sales codes. A manual search for the same revision returned 41 models. Search 119720 and select M8A 119720 0002 Rev. 00. | [**Saved**](evidence/cases/T16/README.md) · [PDF pp. 1–3](https://www.hepsa.mx/image/catalog/pdf/f5aa85ec105be164aa456b1fdaaafcc7-CTGarruchaManual2C.pdf#page=1) · [SÜD search](https://www.tuvsud.com/en-us/customer-hub/ps-cert) |
| T17 · **Welding gloves** | Suspicious | 2 | The Oslo K sheet specifies reinforced seams but cites the standard glove’s type examination. The public entry names Oslo. The technical file may cover both. | [**Saved**](evidence/cases/T17/README.md) · [Variant](https://hasesafetygloves.com/site/assets/files/185655/dat_kon_oslo_k_3211060.pdf#page=1) · [Standard](https://hasesafetygloves.com/site/assets/files/185653/dat_kon_oslo_100500.pdf#page=1) · [Register](https://www.certipedia.com/certificates/60174154?locale=en) |
| T18 · **Welding gloves** | Suspicious | 2 | Granada K and Granada cite one examination despite different article numbers and seam descriptions. Check which variants the examination covered. | [**Saved**](evidence/cases/T18/README.md) · [Variant](https://hasesafetygloves.com/site/assets/files/185651/dat_kon_granada_k_100336.pdf#page=1) · [Standard](https://hasesafetygloves.com/site/assets/files/185649/dat_kon_granada_100335.pdf#page=1) · [Register](https://www.certipedia.com/certificates/60172944?locale=en) |
| T19 · **Wheel loaders** | Suspicious | 2 | Two German sheets cite an approval for four other models. Another entry for the same holder lists one of the two, ER08. Someone may have copied the wrong number. | [**Saved**](evidence/cases/T19/README.md) · [ER08 p. 2](https://www.everun.de/wp-content/uploads/2018/03/everun_sonderaktion_er08_wandler.pdf#page=2) · [ER25 p. 1](https://www.everun.de/wp-content/uploads/2017/03/everun_er_25_4wd_datenblatt.pdf#page=1) · [Cited record](https://www.certipedia.com/certificates/50257603?locale=en) · [ER08 record](https://www.certipedia.com/certificates/50383103?locale=en) |
| T20 · **Home battery** | Suspicious | 1 | The shop advertises about 2 kWh. The system document lists three other capacities. A separate battery paper includes the size. Component and system coverage may differ. | [**Saved**](evidence/cases/T20/README.md) · [Offer](https://sunshare.de/products/glory-2-05-kwh-solarspeicher) · [System pp. 2, 5](https://cdn.shopify.com/s/files/1/1074/3565/5500/files/sunshare-glory-sicherheit-lvd-konformitaetszertifikat.pdf?v=1784108378#page=2) · [Battery](https://cdn.shopify.com/s/files/1/1074/3565/5500/files/sunshare-glory-cb-zertifikat-semi-solid-batterie.pdf?v=1784108378#page=1) · [Record 1](https://www.certipedia.com/certificates/50692707?locale=en) · [Record 2](https://www.certipedia.com/certificates/50692708?locale=en) |
| T21 · **Jaw winches** | Suspicious | 2 | The document gives six sales codes for a register entry listing three types. One model may have several local codes. | [**Saved**](evidence/cases/T21/README.md) · [PDF pp. 1–2](https://productos.westontools.com.mx/Cargas_Weston/Certificado/CT_Tirforparacable_C.pdf#page=1) · [Register](https://www.certipedia.com/certificates/50638719?locale=en) |
| T22 · **Ratchet tie-down** | Suspicious | 11 | The holder and factory names look different from the register. The address and product type agree. The image is small enough to make a misreading possible. | [**Saved**](evidence/cases/T22/README.md) · [Panel 2](https://image.made-in-china.com/226f3j00zHqaFvWAAbuc/4-Ton-Manual-Tool-Ratchet-Hand-Cable-Wire-Rope-Puller-Come-Along-Winch.webp) · [Register](https://www.certipedia.com/certificates/50374951?locale=en) |
| T24 · **Ratchet tie-down** | Suspicious | 2 | The date and six models agree with the register, but the holder differs. A change of name or licensed production could explain it. | [**Saved**](evidence/cases/T24/README.md) · [Copy A](https://ecdn6.globalso.com/upload/p/807/image_other/2024-01/65964530debad38689.jpg) · [Copy B](https://site.cdnfile.io/www.trustlifting.com/ffd2e055e07b2a7b4e3248e52c3642d8.jpg) · [Register](https://www.certipedia.com/certificates/50423320?locale=en) |
| T25 · **Flat woven sling** | Suspicious | 2 | The holder differs from the register even though the date and seven models agree. The same two sites also display T23 and T24. Check their licensing relationship. | [**Saved**](evidence/cases/T25/README.md) · [Copy A](https://ecdn6.globalso.com/upload/p/807/image_other/2024-01/6596454c30f4826397.jpg) · [Copy B](https://site.cdnfile.io/www.trustlifting.com/76ecb3ea85196ae3a0cb1d351b5b7e7b.jpg) · [Register](https://www.certipedia.com/certificates/50423317?locale=en) |
| T26 · **Inverter report** | Suspicious | 2 | Two reports numbered 006 differ in client, dates and models. A letter supports one copy. Check revisions and co-licensing. A published warning concerns 007, a different report. | [**Saved**](evidence/cases/T26/README.md) · [Report A](https://fuji-solar.com/wp-content/uploads/2022/08/CN21OJTA-006.pdf#page=1) · [Report B](https://apex-solar.de/wp-content/uploads/2023/03/CN21OJTA-006_TR-signed.pdf#page=1) · [Letter p. 3](https://apex-solar.de/wp-content/uploads/2023/03/AN_50570241_0001-0002.pdf#page=3) · [Order](https://www.certipedia.com/certificates/50570241?locale=en) |
| T27 · **Hand hoist range** | Suspicious | 1 | An expired certificate image includes a 2-tonne model. Four related entries list 1, 3 and 5 tonnes. A missing annex or a register omission could explain the gap. | [**Saved**](evidence/cases/T27/README.md) · [Scan](https://www.apollohoist.com/wp-content/uploads/2024/05/GS-1.jpg) · [Main](https://www.certipedia.com/certificates/50280090?locale=en) · [Same day](https://www.certipedia.com/certificates/50283346?locale=en) · [Related 1](https://www.certipedia.com/certificates/50650820?locale=en) · [Related 2](https://www.certipedia.com/certificates/50655103?locale=en) |

[How the two categories work](docs/SCREENING.md) · [80 source records](data/case-sources.csv) · [Field comparisons](data/pairs.csv) · [Report a correction](CONTRIBUTING.md)

## Reproduce the results

[Download the repository ZIP](https://github.com/799ChickenNuggets/tuv-mark-audit/archive/refs/heads/main.zip) or clone it. The [evidence archive](evidence/README.md) includes the images, documents, text extracts and six warning views needed to inspect the comparisons offline. The archive labels every extract and transcription.

Run these commands from the repository root with Python 3.10 or later. They use the standard library.

```sh
python3 tools/check_evidence.py
python3 tools/screen.py --summary
python3 tools/compare_pairs.py
python3 tools/check_history.py
python3 tools/comparisons.py --check
python3 tools/check_registry.py --check
python3 -m unittest discover -s tests
```

The checks verify saved files, repeat the searches and rebuild the counts from recorded observations. Independent authentication still requires the issuer’s records. [Reproduction guide](docs/REPRODUCE.md) · [Data dictionary](docs/DATA.md) · [Independence and rights](NOTICE.md)

## More from the investigation

- [31 cases where regulators identified the original](docs/COMPARISONS.md), including eight where the expiry date stayed the same among 22 with both dates recorded.
- [Same report, different manufacturer](docs/HISTORY.md#h095--a-different-manufacturer-on-the-same-number) and [the expiry underneath the printed expiry](docs/HISTORY.md#h036--what-the-pdf-displays-and-what-it-stores).
- [Five earlier regulator findings](docs/AUTHORITY-NOTICES.md) · [Why four beds shared an adapter certificate](docs/COMPONENTS.md) · [194 Ecer pages](docs/EXPANDED.md) · [First 30 listings](docs/FINDINGS.md)
