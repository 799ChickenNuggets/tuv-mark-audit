# Corrections and contributions

**A discrepancy is a question for the issuer.** Please keep reports about individual traders and unresolved products out of public issues.

For a reproducible data or code correction, include the case or reference ID, the disputed field, the date checked, the corrected value and a public issuer source where available. For OCR bugs, use a short synthetic example. Never upload customer records, chat logs, account pages, signatures, full certificates or unredacted photos.

1. Establish whether the issue is a transcription error, a change since capture or an interpretation problem.
2. Keep the original value and timestamp in a dated correction note. Document what changed and why. Preserve independent evidence of any later certificate.
3. Re-run `python3 tuv_audit.py verify` and `python3 -m unittest discover -s tests` before proposing data changes. Explain any expected count changes.
4. Direct concerns about a specific document to the [TÜV Trademark Association](https://tuev-markenverbund.de/en/missbrauch-melden) or the issuing body. Do not organize mass reports.

The review separates images, register records and physical products. A certificate holder named in an altered document may be a victim of misuse.
