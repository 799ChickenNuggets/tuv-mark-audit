# How to check a TÜV certificate in a product photo

A genuine number can appear on an altered document. And a perfectly ordinary component can explain why a certificate appears beside an unexpected product. Here’s one example of each.

## 1. Find the alteration

Open [page 2 of this scan](https://www.aemps.gob.es/informa/notasInformativas/productosSanitarios/marcadoCEFalso/2026/docs/certificado_F_V1_084924_0004_Rev_02.pdf#page=2) published by AEMPS, Spain’s medical products regulator. Read the small print before opening [the regulator’s comparison](https://www.aemps.gob.es/informa/la-aemps-informa-sobre-la-deteccion-de-un-certificado-de-marcado-ce-falso-del-fabricante-hubei-meibao-biotechnology-co-ltd/).

| Field | Original per AEMPS | Altered copy |
|---|---|---|
| First part | `V1 084924` | `V1 084924` |
| Last digits and revision | `0002 Rev. 01` | `0004 Rev. 02` |
| Issue date | 30 Nov 2018 | 30 Nov 2018 |
| Expiry | 10 Oct 2023 | 10 Oct 2025 |

The manufacturer and products stayed the same. AEMPS reports that TÜV SÜD confirmed the alteration. The finding concerns this document. The notice separately explains why the products could still be sold for a transitional period.

This is [comparison K2](AUTHORITY-NOTICES.md#three-checks-against-false-conclusions). It comes from an official notice, separate from the marketplace scans.

## 2. Try to explain a mismatch

Open [page 12 of this bed manual on Kaufland.de](https://media.cdn.kaufland.de/regulatory/product_manual/original/0c933c9d4d8d8dd9b8ad34b012a8ec9e.pdf#page=12). The certificate in the upper right reads `AN 50489215 0001`. The [TÜV Rheinland entry](https://www.certipedia.com/certificates/50489215?locale=en) for that base describes a power supply.

Why would a bed need a power supply? Look at the drawing on [page 8](https://media.cdn.kaufland.de/regulatory/product_manual/original/0c933c9d4d8d8dd9b8ad34b012a8ec9e.pdf#page=8). It shows a USB connection and LED lighting. That makes component paperwork plausible. The manual alone cannot tell you which adapter was shipped or whether the bed frame has its own approval.

[Three other manuals](COMPONENTS.md) show the same reference. The adapter record showed as no longer valid on the day of the search. That tells us little about its status at the time of any sale.

## 3. Check your own image

1. **Save the context.** Keep the URL, date, exact product model, claim and original image. Check whether the image sits in a company gallery or next to a specific product claim.
2. **Read the whole reference.** Keep letters, leading zeros, final digits and revision. Record the test report number separately. [Local OCR](REPRODUCE.md#3-generate-candidates-from-your-own-files) can suggest a reading. Compare it with the original pixels.
3. **Use the issuer printed on the document.** Try [TÜV Rheinland’s Certipedia](https://www.certipedia.com/) or [TÜV SÜD’s Certificate Explorer](https://www.tuvsud.com/en-us/customer-hub/ps-cert/). Check exactly which fields the result confirms.
4. **Compare the holder, product, model list and dates.** Look for separate approvals, components and brand variants. A missing warning or search result leaves the question open.
5. **Ask the issuer about the exact copy** if the mismatch remains. The [TÜV Trademark Association accepts reports](https://tuev-markenverbund.de/en/missbrauch-melden). A certificate holder can itself be the victim of misuse.

[Back to the investigation](../README.md) · [See the three marketplace discrepancies](EXPANDED.md)
