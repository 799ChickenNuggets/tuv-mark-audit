from pathlib import Path
import tempfile
import unittest

import tuv_audit
from tools.check_followup import DATA, recount, summary
from tools.check_components import check as component_check


class FollowupTests(unittest.TestCase):
    def test_components(self):
        counts = component_check()
        self.assertEqual((counts["pdfs"], counts["distinct_digests"], counts["bed_manuals"],
                          counts["hosts"], counts["files_verified"]), (5, 5, 4, 3, 0))
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "C01.pdf").write_bytes(b"incorrect data")
            with self.assertRaises(ValueError):
                component_check(Path(d))

    def test_denominators(self):
        a = recount()
        self.assertEqual((a["pages"], a["any_reviewed_image"], a["same_base_conflict"]),
                         (194, 186, 106))
        self.assertEqual(a["different_prefix_only"], 80)
        self.assertEqual(a["none_of_the_reviewed_images"], 8)
        self.assertEqual((a["image_links"], a["links_with_full_text"]), (375, 342))
        self.assertEqual((a["documents"], a["number_groups"], a["same_prefix_documents"]),
                         (12, 10, 3))
        self.assertEqual(a["pages_per_profile"], dict(G1=71, G2=49, G3=46, G4=28))

    def test_overlapping_pages(self):
        a = recount()
        self.assertEqual(a["multiple_same_base_conflicts"], 7)
        self.assertEqual([a["pages_per_document"][k] for k in ("A1", "A2", "A3")],
                         [71, 29, 13])
        self.assertEqual(a["full_text_pages_per_document"]["A1"], 42)
        self.assertEqual(a["same_base_conflict"], 71 + 29 + 13 - 7)

    def test_summary(self):
        output = summary(recount())
        self.assertIn("194 selected pages across 4 profiles", output)
        self.assertIn("3 scans with conflicting records on 106 distinct pages", output)
        self.assertIn("113 appearances - 7 repeat appearances = 106 pages", output)
        self.assertIn("80 pages link only", output)
        self.assertIn("8 pages link none", output)

    def test_summary_counts_extra_appearances_per_page(self):
        # A page with three linked A images contributes two extra appearances.
        counts = recount()
        counts["pages_per_document"]["A2"] += 1
        self.assertIn("114 appearances - 8 repeat appearances = 106 pages", summary(counts))

    def test_broken_rows(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            for name in ("followup-documents.csv", "followup-pages.csv"):
                (folder / name).write_bytes((DATA / name).read_bytes())
            p = folder / "followup-pages.csv"
            original = p.read_text()
            for extra in ("G1,A1,,29", "G1,A2,A2,1", "G1,,A1,1", "G1,A1 A1,,1",
                          "G2,A2,,0", "G2,Z1,,3", "G3,B5,,-4", "G2,A3,A3,1,extra"):
                with self.subTest(extra=extra):
                    p.write_text(original + extra + "\n")
                    with self.assertRaises(ValueError):
                        recount(folder)


class AdditionalFormats(unittest.TestCase):
    def test_other_formats(self):
        for text, expected, sheet in (
            ("HD 12345678 0007", "HD 12345678", "0007"),
            ("DD1234567-3", "DD 1234567-3", None),
            ("SX 1234567-1", "SX 1234567-1", None),
            ("A3 12345678 0002", "A3 12345678", "0002"),
            ("CU 12345678", "CU 12345678", None),
            ("N8A 10 01 00000 001", "N8A 10 01 00000 001", None),
            ("N8 10 01 00000 004", "N8 10 01 00000 004", None),
            ("E8A100100000003", "E8A 10 01 00000 003", None),
            ("G1.000012.0004.Rev.02", "G1 000012 0004 Rev. 02", None),
            ("V1 000012 0002 Rev. 01", "V1 000012 0002 Rev. 01", None),
            ("G2M 000012 0004 REV 04", "G2M 000012 0004 Rev. 04", None),
        ):
            with self.subTest(text=text):
                c, = tuv_audit.extract(text)
                self.assertEqual((c["base"], c["sheet"]), (expected, sheet))

    def test_prefix_and_revision_are_never_silently_substituted(self):
        c, = tuv_audit.extract("DD 12345678 0001")
        self.assertEqual(tuv_audit.compare(c, [{"base": "HD 12345678", "source": "a"}]),
                         {"relation": "prefix_conflict", "sources": []})
        c, = tuv_audit.extract("V1.000012.0002.Rev.02")
        self.assertFalse(tuv_audit.compare(c, [{"base": "V1 000012 0002 Rev. 01", "source": "a"}])["sources"])
        for text in ["V1 000012 0002", "DD 1234567", "HD 1234567-1X", "N8A 11 22 3333 444",
                     "G1.001234.0002.Rev.00A", "CE 0197", "YE8A100100000003"]:
            self.assertEqual(tuv_audit.extract(text), [])
