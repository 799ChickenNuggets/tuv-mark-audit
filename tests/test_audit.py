from pathlib import Path
import json
import shutil
import tempfile
import unittest
from unittest.mock import patch

import tuv_audit as t


class CandidateChecks(unittest.TestCase):
    def single(self, raw):
        found = t.extract(raw)
        self.assertEqual(len(found), 1)
        return found[0]

    def test_base_and_sheet(self):
        for raw in ("AQ 50500815 0001", "aq505008150001", "AQ-50500815-0001", "ＡＱ\u00a050500815 0001"):
            c = self.single(raw)
            self.assertEqual((c["base"],c["sheet"]),("AQ 50500815","0001"))
        self.assertIsNone(self.single("AN 50500807")["sheet"])

    def test_unrelated_numbers(self):
        for raw in ("Report No. 50189439 002", "CE 0123", "Order 180204146", "1111253227",
                    "MIC-ASR2532127", "ID 1111253227", "EAN 0123456789012", "XAS 12345678",
                    "AB 12345678", "R 1234567890", "AQ 1234567890123", "AS 12345678",
                    "S 1234567", "S\n12345678", "AN 505008O7 0001", "AQ 5050\n0815"):
            with self.subTest(raw=raw):
                self.assertEqual(t.extract(raw), [])

    def test_mark_ids(self):
        for s in ("Certipedia ID 0111253227","TÜV Rheinland ID: 0111253227","Prüfzeichen-ID 0111253227"):
            c = self.single(s)
            self.assertEqual(c["base"],"0111253227")
            self.assertEqual(t.compare(c,[])["relation"],"different_identifier_type")

    def test_sud_versions(self):
        for a,b in (("Z1A141189751001","Z1A 14 11 89751 001"),
                    ("M8A 14 11 89751 003","M8A 14 11 89751 003"),
                    ("Z1 089751 0014 rev 00","Z1 089751 0014 Rev. 00"),
                    ("Z1A 121468 0002 Rev. 00","Z1A 121468 0002 Rev. 00"),
                    ("M8A 089751 0012 Rev. 01","M8A 089751 0012 Rev. 01")):
            self.assertEqual(self.single(a)["base"],b)
        self.assertFalse(t.extract("Z1 089751 0014"))
        self.assertEqual(t.compare(self.single("Z1A141189751001"), t.rows(t.DATA,"records"))["sources"],[])

    def test_prefix_collision(self):
        rec = [{"base":"AK 12345678","source":"only_AK"}]
        c = t.compare(self.single("AE 12345678"),rec)
        self.assertEqual(c,{"relation":"prefix_conflict","sources":[]})
        self.assertEqual(t.compare(self.single("AK 12345678"),rec)["sources"],["only_AK"])

    def test_scope_pages_retained(self):
        self.assertEqual(t.compare(self.single("S 50541324 0001"),t.rows(t.DATA,"records"))["sources"],
                         ["R06a","R06b"])

    def test_no_invented_corrections(self):
        self.assertFalse(t.extract("4Q505008150001\nZIA141189751001\n850541324"))
        self.assertEqual(t.compare(self.single("AQ 30400815 001"),t.rows(t.DATA,"records"))["relation"],
                         "absent_from_local_subset")

    def test_each_line_and_multiple(self):
        data = t.extract("noise\nAE 50679241 0001 + S 50541324\nAN 50500807")
        self.assertEqual([x["line"] for x in data],[2,2,3])
        self.assertEqual([x["base"] for x in data],["AE 50679241","S 50541324","AN 50500807"])

    def test_byte_duplicates(self):
        file = t.DATA.parent/"examples"/"excerpt.txt"
        with patch("tuv_audit.scan",wraps=t.scan) as f:
            a,b = list(t.analyze([file,file]))
            f.assert_called_once()
            self.assertEqual(a["candidates"],b["candidates"])
            self.assertEqual(b["duplicate_of"],1)
            self.assertEqual(a["name"],"excerpt.txt")
            self.assertNotIn(str(file.parent),json.dumps(a))

    def test_backend_failure(self):
        with patch("tuv_audit.subprocess.run") as proc:
            proc.return_value.returncode = 1
            with self.assertRaises(ValueError):
                t.scan(t.DATA/"regions.csv",engine="tesseract")


class EvidenceChecks(unittest.TestCase):
    def test_unknown_hash(self):
        item = next(t.identify([t.DATA / "listings.csv"]))
        self.assertIsNone(item["matched_graphic"])
        self.assertEqual(item["prior_readings"], [])

    def test_known_hash(self):
        digest = t.unique(t.rows(t.DATA, "graphics"), "graphic")["I03"]["sha256"]
        with patch("tuv_audit.sha256", return_value=digest):
            item = next(t.identify(["local-copy.webp"]))
        self.assertEqual(len(item["listing_refs"]), 13)
        self.assertEqual([x["base"] for x in item["prior_readings"]],["AM 50451462","AM 50451460"])

    def test_release(self):
        result = t.verify()
        self.assertEqual([result[k] for k in ("listings","graphic_hashes","repeated_hashes","regions",
                                              "references","appearances")],[30,7,6,13,9,54])
        self.assertEqual(result["registration"],{"registered_base":5,"image_only":4})
        self.assertEqual(result["status"],{"inquiry_no_banner":23,"no_longer_promoted":7})
        self.assertEqual(result["classification"]["priority"],2)
        self.assertEqual(result["image_files_verified"],0)

    def test_distinct_controls(self):
        ref = t.unique(t.rows(t.DATA,"references"),"ref")
        reg = t.unique(t.rows(t.DATA,"records"),"source")
        self.assertFalse(any("50679241" in x["base"] for x in ref.values()))
        self.assertNotIn("AF0104A", reg["R06a"]["models"].split()+reg["R06b"]["models"].split())
        self.assertIn("AF0104A",reg["R07"]["models"].split())
        self.assertIn("HRL5050A",reg["S01"]["models"].split())
        self.assertTrue({"HRL0525","HRL0525B","HRL0525C"}.isdisjoint(reg["S01"]["models"].split()))

    def test_corruption(self):
        for name, old, new in (("regions","178,713","88999,713"),
                               ("appearances","P01,I01,T01","P02,I01,T01"),
                               ("references","R06a R06b","R06a"),
                               ("references","AM 50451462","AE 50451462"),
                               ("listings","P01,P","P01,D"),
                               ("ocr_baseline","I01,T02","I01,T01"),
                               ("S01","HRL5050A","HRL5059A")):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as td:
                folder = Path(td)/"test"
                shutil.copytree(t.DATA,folder)
                file = folder / (name+(".json" if name=="S01" else ".csv"))
                original = file.read_text(encoding="utf-8")
                self.assertIn(old,original)
                file.write_text(original.replace(old,new,1),encoding="utf-8")
                with self.assertRaises(ValueError):
                    t.verify(folder)

    def test_wrong_image(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td)/"I01.webp").write_bytes(b"placeholder")
            with self.assertRaisesRegex(ValueError,"image bytes differ"):
                t.verify(images=td)


if __name__ == "__main__":
    unittest.main()
