from pathlib import Path
import shutil
import tempfile
import unittest

from tools import check_history, compare_pairs, screen


class FormReview(unittest.TestCase):
    def grade(self, observed, link="base", form="scan", **options):
        return screen.classify(form, link, observed, **options)[0]

    def test_masked_pair_inputs(self):
        matched = compare_pairs.audit()
        self.assertEqual({k for k, v in matched.items() if v["pair_for_review"]},
                         {"T08", "T09", "T23"})
        self.assertFalse(matched["T01"]["same_printed_reference"])
        self.assertFalse(matched["T01"]["same_report"])
        summary = screen.evaluate()
        for case, result in matched.items():
            self.assertEqual(result["pair_for_review"],
                             summary["review"][case]["basis"] == "paired copies")
        self.assertEqual(matched["T08"]["changed_fields"], ["holder"])
        self.assertEqual(matched["T09"]["changed_fields"], ["scope"])

    def test_unknown_or_contradicted_fields_never_supply_pair_support(self):
        rows = {r["side"]: r for r in check_history.read(screen.DATA / "pairs.csv")
                if r["case"] == "T09"}
        for row, key, value in (("register", "technical", "another model family"),
                                ("register", "base", ""), ("register", "issued", ""),
                                ("display", "technical", ""), ("display", "scope", ""),
                                ("comparison", "version", "V2"), ("comparison", "report", "")):
            altered = {k: v.copy() for k, v in rows.items()}
            altered[row][key] = value
            self.assertFalse(compare_pairs.compare(altered)["pair_for_review"])
        with self.assertRaises(ValueError):
            compare_pairs.compare({"display": rows["display"]})

    def test_strong_evidence_requires_a_copy_and_an_issuer_match(self):
        full = screen.PAIR | {"scope"}
        self.assertEqual(self.grade(full, form="annex"), screen.HIGH)
        for flag in full:
            self.assertNotEqual(self.grade(full - {flag}), screen.HIGH, flag)
        for link in ("digits", "none"):
            self.assertIsNone(self.grade(full, link))
        for form in ("sales_sheet", "declaration", "linked_file"):
            self.assertEqual(self.grade(full, form=form), screen.REVIEW)

    def test_holder_must_be_readable(self):
        full = screen.PAIR | {"holder"}
        self.assertEqual(self.grade(full), screen.HIGH)
        self.assertIsNone(self.grade(full | {"holder_hidden"}))
        self.assertEqual(self.grade({"holder"}), screen.REVIEW)

    def test_circumstantial_route_and_its_removal(self):
        self.assertEqual(self.grade(screen.TRACE), screen.HIGH)
        self.assertEqual(self.grade(screen.TRACE, paired_only=True), screen.REVIEW)
        for flag in screen.TRACE:
            self.assertNotEqual(self.grade(screen.TRACE - {flag}), screen.HIGH, flag)
        for qualifier in ("possible_sku", "other_approval", "holder_hidden"):
            self.assertEqual(self.grade(screen.TRACE | {qualifier}), screen.REVIEW)

    def test_explanation_and_negative_controls(self):
        weak = {"expired", "repost", "same_template", "local_trace", "seller_differs",
                "model_layer", "holder_hidden", "possible_sku"}
        self.assertIsNone(self.grade(weak))
        for flag in ("component", "explained", "unreadable"):
            self.assertIsNone(self.grade(screen.TRACE | {flag}))
        with self.assertRaises(ValueError):
            self.grade({"misspelling"})

    def test_independent_and_dependent_checks(self):
        for flag in ("licence", "directive_edition", "directive_subject"):
            self.assertEqual(self.grade({flag}, "digits"), screen.REVIEW)
            self.assertIsNone(self.grade({flag}, "digits", "sales_sheet"))
        for flag in ("models", "rating", "capacity", "holder", "scope"):
            self.assertIsNone(self.grade({flag}, "digits"))
            self.assertEqual(self.grade({flag}, "version"), screen.REVIEW)
        self.assertEqual(self.grade({"models", "possible_sku", "model_layer"}), screen.REVIEW)

    def test_related_report_numbers_are_not_certificate_matches(self):
        clues = {"client", "models", "same_report", "dated_copy", "order_matches"}
        self.assertEqual(self.grade(clues, "linked_order", "test_report"), screen.REVIEW)
        self.assertIsNone(self.grade(clues, "digits", "test_report"))
        for flag in clues:
            self.assertIsNone(self.grade(clues - {flag}, "linked_order", "test_report"))


class ReleaseCounts(unittest.TestCase):
    def test_primary_sample_and_sensitivity(self):
        result = screen.evaluate()
        self.assertEqual(result["tiers"], {screen.HIGH: 4, screen.REVIEW: 23})
        self.assertEqual(result["strict_pair_rule"], {screen.HIGH: 3, screen.REVIEW: 24})
        self.assertEqual(result["without_code_only_groups"],
                         dict(groups=21, linked_pages=225, tiers={screen.HIGH: 4, screen.REVIEW: 17}))
        self.assertEqual(result["paired_without_code_only"]["tiers"],
                         {screen.HIGH: 3, screen.REVIEW: 18})
        self.assertEqual([k for k, v in result["review"].items() if v["tier"] == screen.HIGH],
                         ["T01", "T08", "T09", "T23"])
        self.assertEqual(result["review"]["T14"]["basis"], "rating or capacity")
        self.assertEqual(sum(v["tier"] is None for v in result["review"].values()), 3)

    def test_unique_page_union_and_multiple_images(self):
        r = screen.evaluate()
        self.assertEqual((r["earlier_sample_size"], r["earlier_direct_conflict_pages"]),
                         (194, 106))
        self.assertEqual((r["earlier"], r["additional"], r["linked_pages"]), (158, 100, 258))
        self.assertEqual(r["urls_touching_tier"], {screen.HIGH: 80, screen.REVIEW: 180})
        self.assertEqual(r["urls_in_both"], 2)
        self.assertEqual(sum(r["pages_by_case"].values()), 318)
        self.assertEqual(r["by_channel"]["supplier"], 8)
        self.assertEqual([r["pages_by_case"][k] for k in ("T23", "T24", "T25")], [2, 2, 2])
        self.assertEqual(r["pages_by_case"]["T07"], 46)
        self.assertEqual(r["pages_by_case"]["T12"], 15)
        self.assertEqual(sum(r["by_channel"].values()), r["linked_pages"])

    def test_range_page_is_one_case_and_one_url(self):
        r = screen.evaluate()
        self.assertEqual(r["pages_by_case"]["T27"], 1)
        self.assertEqual(r["review"]["T27"]["tier"], screen.REVIEW)
        self.assertEqual(r["review"]["T27"]["basis"], "rating or capacity")

    def test_corrupt_mappings_fail_loudly(self):
        with tempfile.TemporaryDirectory() as d:
            here = Path(d)
            for path in screen.DATA.glob("*.csv"):
                shutil.copyfile(path, here / path.name)
            for name, old, new in (("screen", ",B5 B6 B7,", ",B5 B6,"),
                                   ("screen", ",A2,", ",A1 A2,"),
                                   ("screen", ",scan,base,", ",scan,digits,"),
                                   ("screen-pages", ",T08,5", ",T08,0"),
                                   ("screen-pages", ",T09,2", ",T08,2"),
                                   ("screen-pages", ",T10,30", ",T10 T10,30")):
                path = here / (name + ".csv")
                clean = path.read_text(encoding="utf-8")
                self.assertIn(old, clean)
                path.write_text(clean.replace(old, new, 1), encoding="utf-8")
                with self.assertRaises(ValueError):
                    screen.evaluate(here)
                path.write_text(clean, encoding="utf-8")

    def test_historical_material_stays_separate(self):
        h = check_history.verify()
        self.assertEqual(h["all_groups"]["references"], 124)
        self.assertEqual(h["explicit_comparisons"]["references"], 31)
        self.assertEqual(h["explicit_comparisons"]["warning_text"]["no_fragment_hit"], 3)
        self.assertEqual((h["numbered_scans"], h["groups_with_scans"]), (37, 36))
        self.assertEqual(h["total_distinct_bodies"], 193)
        self.assertEqual(h["all_hashes_checked"], 0)
        self.assertEqual(h["warning_views_replayed"], 0)
        self.assertEqual(check_history.number_key("0197/ XY 0012 03 Rev. 02"), "XY001203")
        self.assertNotEqual(check_history.number_key("XY 0012 03"), "XY001204")


if __name__ == "__main__":
    unittest.main()
