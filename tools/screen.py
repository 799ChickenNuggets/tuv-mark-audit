#!/usr/bin/env python3
"""Replay a two-tier document review from human-coded evidence, with no network calls."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re

if __package__:
    from .check_followup import recount
else:
    from check_followup import recount

DATA = Path(__file__).resolve().parents[1] / "data"
HIGH, REVIEW = "Likely fraud", "Suspicious"
FIELDS = "case channel subject evidence issuer_link observations prior_images question"
LINK_FIELDS = "channel cases pages"
CHANNELS = {"Ecer", "Made-in-China", "supplier", "retailer", "product site"}
EVIDENCE = {"scan", "annex", "declaration", "sales_sheet", "linked_file", "test_report"}
# issuer_link refers to the registration on the document. An associated licence
# has its own check. A number match alone is never a discrepancy.
LINKS = {"base", "version", "digits", "none", "linked_order"}
SIGNALS = {
    "holder", "scope", "models", "rating", "capacity", "licence",
    "directive_subject", "directive_edition", "different_copy",
    "same_report", "same_details", "record_backs_copy", "other_record",
    "same_variants", "local_trace", "model_layer", "possible_sku",
    "other_approval", "component", "explained", "unreadable",
    "expired", "repost", "same_template", "holder_hidden", "seller_differs",
    "client", "dated_copy", "order_matches",
}
RECORD = {"base", "version"}
PAIR = {"different_copy", "same_report", "same_details", "record_backs_copy"}
TRACE = {"holder", "scope", "other_record", "same_variants", "local_trace"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def classify(evidence, issuer_link, observations, *, paired_only=False):
    """Return a review label and its basis, or no label. Inputs require human review."""
    obs = set(observations)
    require(evidence in EVIDENCE and issuer_link in LINKS, "Unknown evidence or match type")
    require(obs <= SIGNALS, f"Unknown observation {obs - SIGNALS}")
    if obs & {"unreadable", "explained", "component"}:
        return None, "excluded"
    direct = issuer_link in RECORD
    face = evidence in {"scan", "annex"}
    # A regional sales code, including text added to the PDF, can be a legitimate
    # mapping. Requiring a substantive identity or product change also blocks an
    # inference from a missing model, obscured holder, expiry or template alone.
    if face and direct and not obs & {"possible_sku", "other_approval"}:
        if PAIR <= obs and ("scope" in obs or ("holder" in obs and "holder_hidden" not in obs)):
            return HIGH, "paired copies"
        if not paired_only and TRACE <= obs and "holder_hidden" not in obs:
            return HIGH, "corroborating scan and local trace"
    if face and "directive_subject" in obs:
        return REVIEW, "directive subject"
    if face and "directive_edition" in obs:
        return REVIEW, "directive edition"
    if face and "licence" in obs:
        return REVIEW, "associated licence"
    # Report references can be shared within a family. A different edition
    # with a traceable order and conflicting client and models warrants review.
    if evidence == "test_report" and issuer_link == "linked_order":
        if {"client", "models", "same_report", "dated_copy", "order_matches"} <= obs:
            return REVIEW, "conflicting report copies"
    if direct:
        if obs & {"rating", "capacity"}:
            return REVIEW, "rating or capacity"
        if "scope" in obs:
            return REVIEW, "product scope"
        if "holder" in obs and "holder_hidden" not in obs:
            return REVIEW, "holder"
        if "models" in obs:
            return REVIEW, "sales codes" if "possible_sku" in obs else "model coverage"
    return None, "insufficient evidence"


def read(path, columns):
    with path.open(newline="", encoding="utf-8-sig") as src:
        items = csv.DictReader(src)
        require(items.fieldnames == columns.split(), f"Schema mismatch in {path.name}")
        for row in items:
            require(None not in row and None not in row.values(), f"Malformed {path.name}")
            yield row


def tokens(value):
    seq = value.split()
    require(" ".join(sorted(set(seq))) == value, f"Expected sorted unique values in {value!r}")
    return set(seq)


def assess(rows, paired_only=False, omit_sku_only=False):
    out = {}
    for case, r in rows.items():
        obs = tokens(r["observations"])
        label, reason = classify(r["evidence"], r["issuer_link"], obs, paired_only=paired_only)
        if omit_sku_only and reason == "sales codes":
            label, reason = None, "possible mapping"
        out[case] = {"tier": label, "basis": reason}
    return out


def evaluate(folder=DATA):
    """Union page patterns before summing. The two samples remain distinct."""
    baseline = recount(folder)
    first = {r["document"]: r for r in read(folder / "followup-documents.csv",
                                              "document profile number_group prefix_match")}
    rows, mapping = {}, {}
    for r in read(folder / "screen.csv", FIELDS):
        k = r["case"]
        require(k not in rows and re.fullmatch(r"[A-Z][0-9]{2}", k), f"Invalid or duplicate case {k}")
        require(r["channel"] in CHANNELS and r["subject"] and r["question"], k)
        rows[k] = r
        for img in tokens(r["prior_images"]):
            require(img in first and img not in mapping, f"Invalid image map {img}")
            require(r["channel"] == "Ecer", k)
            expected = "base" if first[img]["prefix_match"] == "same" else "digits"
            require(r["issuer_link"] == expected, f"Changed prefix interpretation for {img}")
            mapping[img] = k
    require(set(mapping) == set(first), "Incomplete earlier sample")
    for group in {r["number_group"] for r in first.values()}:
        require(len({mapping[i] for i in first if first[i]["number_group"] == group}) == 1,
                f"Split document family {group}")
    patterns = []
    for r in read(folder / "followup-pages.csv", "profile images repeated_in_text pages"):
        ids = frozenset(mapping[i] for i in tokens(r["images"]))
        patterns.append(("earlier", ids, int(r["pages"])))
    extra = set()
    for r in read(folder / "screen-pages.csv", LINK_FIELDS):
        ids = frozenset(tokens(r["cases"]))
        require(ids and ids not in extra and ids <= rows.keys(), f"Invalid page group {ids}")
        require(all(rows[i]["channel"] == r["channel"] and not rows[i]["prior_images"]
                    for i in ids), "Overlapping samples or inconsistent channel")
        require(re.fullmatch(r"[1-9][0-9]*", r["pages"]), "Expected a positive URL count")
        extra.add(ids)
        patterns.append(("additional", ids, int(r["pages"])))
    require(set().union(*(s for _, s, _ in patterns)) == set(rows), "Case without page evidence")

    def count(assessments):
        total = Counter(v["tier"] for v in assessments.values() if v["tier"])
        counts, per_case, channels, tier_urls = Counter(), Counter(), Counter(), Counter()
        for cohort, ids, n in patterns:
            hits = [i for i in ids if assessments[i]["tier"]]
            if hits:
                counts[cohort] += n
                per_case.update(dict.fromkeys(hits, n))
                channels[rows[hits[0]]["channel"]] += n
                tier_urls.update(dict.fromkeys({assessments[i]["tier"] for i in hits}, n))
        return dict(tiers=dict(total), groups=sum(total.values()), linked_pages=sum(counts.values()),
                    earlier=counts["earlier"], additional=counts["additional"],
                    by_channel=dict(channels), pages_by_case=dict(sorted(per_case.items())),
                    urls_touching_tier=dict(tier_urls),
                    urls_in_both=sum(tier_urls.values()) - sum(counts.values()))

    main = assess(rows)
    summary = count(main)
    summary["earlier_sample_size"] = baseline["pages"]
    summary["earlier_direct_conflict_pages"] = baseline["same_base_conflict"]
    summary["basis"] = dict(Counter(v["basis"] for v in main.values() if v["tier"]))
    summary["evidence"] = dict(Counter(rows[k]["evidence"] for k, v in main.items() if v["tier"]))
    summary["strict_pair_rule"] = count(assess(rows, paired_only=True))["tiers"]
    smaller = count(assess(rows, omit_sku_only=True))
    summary["without_code_only_groups"] = {k: smaller[k] for k in ("tiers", "groups", "linked_pages")}
    both = count(assess(rows, paired_only=True, omit_sku_only=True))
    summary["paired_without_code_only"] = {k: both[k] for k in ("tiers", "groups", "linked_pages")}
    summary["review"] = {k: dict(subject=rows[k]["subject"], **v) for k, v in main.items()}
    return summary


def describe(s):
    return "\n".join((
        f"{s['groups']} commercial review groups across {s['linked_pages']} distinct page URLs",
        f"  {HIGH}: {s['tiers'].get(HIGH, 0)}   {REVIEW}: {s['tiers'].get(REVIEW, 0)}",
        f"  Earlier sample: {s['earlier']} of {s['earlier_sample_size']} pages with a retained issue",
        f"  Additional pages linked to retained issues: {s['additional']}",
        f"  Requiring paired copies for the higher tier: {s['strict_pair_rule'].get(HIGH, 0)}",
        f"  Dropping regional-code questions alone: {s['without_code_only_groups']['groups']} groups",
        "No prevalence estimate or finding of intent. Issuer and regulator notices are counted separately.",
    ))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--summary", action="store_true", help="show the short result")
    values = evaluate()
    print(describe(values) if cli.parse_args().summary else json.dumps(values, indent=2))
