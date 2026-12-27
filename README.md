**I had too many tokens #1**  ·  27 December 2026

# One TÜV number, two very different products

One certificate image says **chain block**. Another says **flat woven lifting sling**. Both show the same registration, test report, date, holder and six model codes. TÜV Rheinland’s register lists the sling.

I used spare OpenAI tokens and Codex to read the small print in marketplace pictures and product PDFs, then checked the claims against public records. I found **27 distinct document issues across 258 commercial page URLs** in a targeted search. Several sites repeat a whole gallery on every listing.

| Review category | Groups | Distinct URLs | Examples |
|---|---:|---:|---|
| **Likely fraud** | **4** | 80 | Chain block versus sling, different holders on a cable-tie annex and a round sling, heater number registered to a hot tub |
| **Suspicious** | **23** | 180 | A 10-tonne hoist linked to ratings ending at 5 tonnes, two German wheel loaders citing four other models, unresolved sales codes |

Two supplier pages appear in both rows, so 80 + 180 − 2 = 258. One pair of round-sling copies even shares the same 15-digit serial number.

**None of the 27 has been confirmed counterfeit in this investigation.** “Likely fraud” means the document looks materially altered. It makes no finding about a person, a seller’s knowledge or a product’s safety.

The heater is the weakest of the four. It accounts for 71 URLs and depends on a different comparison number and a possible editing trace. Requiring paired copies supported by the register gives **3 likely and 24 suspicious**. The stricter pairings account for nine URLs.

[Read the method and all findings](docs/SCREENING.md) · [Browse the coded evidence](data/screen.csv) · [Check the paired fields](data/pairs.csv) · [Test for image reuse](docs/REPRODUCE.md#compare-decoded-images)

## Which copies did regulators actually flag?

Separately, I collected **124 additional historical number groups** from regulator alerts. In **31**, an authority explicitly describes the genuine credential behind a disputed number. Searches for number fragments missed **34** of the 124, including three of those 31. These cases are excluded from the commercial totals.

- **[Face masks added to the product list](docs/HISTORY.md#h057--face-masks-added-to-a-medical-certificate)** · Compare the same line in a warning, a manufacturer’s image and a second PDF.
- **[Same report and dates, different manufacturer](docs/HISTORY.md#h095--a-different-manufacturer-on-the-same-number)** · The regulator scan and the holder’s image also share the same predecessor reference.
- **[A report number and expiry hidden underneath others](docs/HISTORY.md#h036--what-the-pdf-displays-and-what-it-stores)** · Run a file-specific check against a regulator’s PDF.
- **[31 side-by-side comparisons](docs/COMPARISONS.md)** · Each row links to the notice. In eight of the 22 with both expiry dates available, the dates were identical.
- **[34 cases a number search missed](docs/WARNING-SEARCH.md)** · Two Spanish notices say TÜV Rheinland told German health authorities about the fakes. A third also reports issuer confirmation.

## Reproduce the results

Use Python 3.10 or later. These commands run offline with the standard library.

```sh
python3 tools/screen.py --summary
python3 tools/compare_pairs.py
python3 tools/check_history.py
python3 tools/comparisons.py --check
python3 tools/check_registry.py --check
python3 -m unittest discover -s tests
```

To check the two documented alterations, [download and compare five public files](docs/HISTORY.md#check-the-five-source-files). The checker verifies their hashes.

The tables preserve field comparisons, labels and page overlap. The original images, links and numbers of unresolved cases are withheld to avoid identifying businesses through unverified claims. You can reproduce the decision rules and counts. Independent authentication of those images requires the originals. The historical examples provide direct sources.

[OCR and reproduction guide](docs/REPRODUCE.md) · [Data dictionary](docs/DATA.md) · [Corrections](CONTRIBUTING.md) · [Independence and rights](NOTICE.md)

## Earlier work

[194 selected Ecer pages](docs/EXPANDED.md) · [Five earlier regulator findings](docs/AUTHORITY-NOTICES.md) · [Why four beds shared an adapter certificate](docs/COMPONENTS.md) · [First 30 listings](docs/FINDINGS.md)
