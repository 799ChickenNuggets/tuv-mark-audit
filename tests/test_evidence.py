from collections import Counter
import csv
from pathlib import Path
import tempfile
import unittest

from tools import check_history, check_copies, check_registry, comparisons, compare_images


class EvidenceIndex(unittest.TestCase):
    def test_reused_images_are_not_new_document_counts(self):
        self.assertEqual(compare_images.replay(), {"identical pixels":3, "different pixels":2,
                                                  "different sizes":3})
        self.assertEqual(compare_images.compare_fields((20,30),(20,30),True,0,0), "identical files")
        self.assertEqual(compare_images.compare_fields((20,30),(20,30),False,0,0), "identical pixels")
        self.assertEqual(compare_images.compare_fields((20,30),(20,30),False,1,1), "different pixels")
        self.assertEqual(compare_images.compare_fields((20,30),(30,20),False), "different sizes")

    def test_pixel_comparison_never_resizes_or_conflates_byte_changes(self):
        for same, changed, peak in [(True,1,1), (False,0,1), (False,1,0),
                                     (False,601,1), (False,4,256), (False,None,None)]:
            with self.assertRaises(ValueError):
                compare_images.compare_fields((20,30), (20,30), same, changed, peak)
        with self.assertRaises(ValueError):
            compare_images.compare_fields((1,2), (2,1), False, 0, 0)
        with self.assertRaises(ValueError):
            compare_images.compare_fields((1,2), (2,1), True)

    def test_comparison_index(self):
        rows = comparisons.comparisons()
        self.assertEqual(len({r['family_id'] for r in rows}), 31)
        self.assertEqual(Counter(map(comparisons.expiry, rows)),
                         {'same': 8, 'later': 13, 'earlier': 1, 'missing': 9})
        self.assertEqual(comparisons.build(), comparisons.INDEX.read_text(encoding="utf-8"))

    def test_separate_register_check(self):
        notices, registers = check_registry.review()
        self.assertEqual(len(notices), 34)
        self.assertEqual(Counter(r['record_match'] for r in registers.values()),
                         {'same_reference':7, 'base_only':11, 'different_prefix':6, 'no_record_returned':5})
        self.assertEqual(check_registry.build(notices, registers),
                         check_registry.INDEX.read_text(encoding="utf-8"))
        self.assertEqual({k for k, r in notices.items() if r['issuer_confirmation']},
                         {'H053','H054','H056'})
        self.assertEqual({k for k, r in notices.items() if r['comparison']=='same_number'},
                         {'H053','H056','H057'})

    def test_search_is_bound_to_the_actual_query(self):
        refs, ranked = check_registry.review()
        row = ranked["H095"]
        for change in ({"url": ranked['H099']['url']},
                       {"resolved_url": "https://example.org"},
                       {"displayed_reference": "DD 60135422 0002"},
                       {"record_status": "zero_results"}):
            with self.assertRaises(ValueError):
                check_registry.result(dict(row, **change), refs["H095"])
        self.assertEqual(check_registry.result(dict(row, displayed_reference="DD 60135422"),
                                               refs["H095"]), "base_only")
        self.assertEqual(check_registry.result(dict(row, displayed_reference="HD 60135422"),
                                               refs["H095"]), "different_prefix")

    def test_illustration_receipts_are_distinct(self):
        fields = check_copies.rows()[:3]
        self.assertEqual(len({v['sha256'] for v in fields}), 3)
        self.assertEqual(len({v['report'] for v in fields}), 1)
        self.assertEqual([v['observed_field'].split()[-1] for v in fields], ['present','absent','absent'])
        self.assertEqual([v['bytes'] for v in fields], ['1871162','6420137','84774'])
        actual = next(r for r in check_history.read(check_registry.DATA / "historical-references.csv")
                      if r["family_id"]=="H057")
        self.assertEqual(actual["reference"], fields[0]["reference"])
        with self.assertRaises(ValueError):
            check_copies.verify(fields[0], b"x" * int(fields[0]['bytes']))

    def test_second_example_matches_the_regional_scan(self):
        alert, comparator = check_copies.rows()[3:]
        self.assertNotEqual(alert["sha256"], comparator["sha256"])
        regional = next(r for r in check_history.read(check_registry.DATA / "historical-regional-scans.csv")
                        if r["family_id"]=="H095")
        for key in ["pdf_page", "sha256", "captured_utc"]:
            self.assertEqual(regional[key], alert[key])
        self.assertEqual(regional["source_url"], alert["url"] + "#page=" + alert["pdf_page"])
        self.assertEqual(regional["report_number_on_scan"], comparator["report"])
        self.assertEqual(regional["reference_on_scan"], comparator["reference"])
        self.assertEqual(regional["document_date"], comparator["issue_date"])

    def test_example_does_not_follow_replaced_urls(self):
        rows = check_copies.rows()
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / 'changed.csv'
            rows[1]['url'] = 'https://example.org/file.pdf'
            with target.open('w', newline='', encoding='utf-8') as stream:
                writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            with self.assertRaises(ValueError):
                check_copies.rows(target)


if __name__ == '__main__':
    unittest.main()
