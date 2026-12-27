import json
import unittest

import tuv_audit
from tools.check_notices import audit, extract_units, norm, read_csv


class NoticeTests(unittest.TestCase):
    def test_metadata_only(self):
        result = audit()
        self.assertEqual(result["snapshots_checked"], 0)
        self.assertNotIn("numeric_hits", result)
        refs = read_csv("authority-notices.csv", "case")
        self.assertEqual(refs["N5"]["probe"], "098883")
        self.assertEqual([x["role"] for x in refs.values()].count("issuer_aware"), 2)
        for row in refs.values():
            with self.subTest(case=row["case"]):
                ref, = tuv_audit.extract(row["printed_reference"])
                self.assertEqual(" ".join(filter(None, (ref["base"], ref["sheet"]))),
                                 row["printed_reference"])

    def test_entire_embedded_table(self):
        rows = [["Control", "50 679 241"], ["second", "02-23"], ["last", "50679241"]]
        payload = json.dumps({"rows": rows}, separators=(",", ":"))
        script = "<script>self.push(" + json.dumps([1, payload]) + ")</script>"
        self.assertEqual(extract_units(script, "embedded_rows"),
                         ["CONTROL50679241", "SECOND0223", "LAST50679241"])
        with self.assertRaises(ValueError):
            extract_units("<script>not a table</script>", "embedded_rows")

    def test_row_boundaries(self):
        page = "<table><tr><td>12 345</td></tr><tr><td>6-78</td></tr></table>"
        self.assertEqual(extract_units(page, "html_table"), ["12345", "678"])
        self.assertEqual(extract_units('{"rows":{"1":"B","0":"A"}}', "indexed_lines"), ["A","B"])
        self.assertEqual(norm("V1.012345&nbsp;0006 Rev. 01"), "V10123450006REV01")


if __name__ == "__main__":
    unittest.main()
