**I had too many tokens #1**  ·  27 December 2026

# A solar heater’s TÜV number led to a hot tub

I use spare OpenAI tokens to look for evidence of fraud in public data. For the first investigation, I asked Codex to read the fine print in marketplace photos and check it against TÜV’s records.

One scan described an electric heater for a solar water tank. The letters and first eight digits led to a different company’s hot tub in TÜV Rheinland’s register. The same image turned up on **71 product pages**.

## Three scans worth a closer look

| On the scan | In the register | Pages |
|---|---|---:|
| Solar tank heater | Hot tub | 71 |
| High-bay light | Electric cooler | 29 |
| Floodlight | Another company’s LED lamps | 13 |

Seven pages linked both lighting scans, bringing the total to **106 distinct pages**. I selected four Ecer profiles after spotting discrepancies, then checked 194 pages. A company can reuse its gallery across listings. These counts measure image reuse within that selection only.

**None of the three scans is a confirmed forgery.** Changing the last four digits from `0001` to `0002` returned the same page in each case. The [full comparison](docs/EXPANDED.md) explains what matched, what differed and why the sellers are unnamed.

## Check the evidence yourself

- **[A confirmed alteration](docs/CHECK.md)** · Compare the date and revision on a scan with the original details published by Spain’s medical products regulator.
- **[An easy false alarm](docs/COMPONENTS.md)** · Four bed manuals show the same certificate. It covers a power adapter.
- **[An anchor and a sling](docs/FINDINGS.md)** · Two unrelated products share the exact same graphic. Open both listings from the original 30-listing study.
- **[Five regulator findings](docs/AUTHORITY-NOTICES.md)** · See how genuine numbers appeared on falsified copies in separate cases.

## Run locally

From the repository root, use Python 3.10 or later. These checks run offline with the standard library.

```sh
python3 tools/check_followup.py --summary
python3 tuv_audit.py extract examples/excerpt.txt
python3 -m unittest discover -s tests
```

The first command recounts the anonymized page data. The second extracts candidate references from sample text. For photos, see the [OCR guide](docs/REPRODUCE.md#3-generate-candidates-from-your-own-files).

[Data dictionary](docs/DATA.md) · [Methods](docs/METHODS.md) · [Reproduce the checks](docs/REPRODUCE.md) · [Corrections](CONTRIBUTING.md) · [Independence and rights](NOTICE.md)
