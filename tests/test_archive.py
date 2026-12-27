from collections import Counter
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools import check_evidence as archive


class TestArchive(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = archive.verify_manifest()

    def test_commercial_links_and_page_overlap(self):
        self.assertEqual(archive.verify_cases(self.manifest), (27, 80, 258))

    def test_search_replay(self):
        self.assertEqual(archive.replay_lookups(self.manifest), 3493)

    def test_exact_status_requires_an_exact_reference(self):
        self.assertEqual(archive.verify_registry(self.manifest), 7)

    def test_positions_keep_duplicates_blanks_and_boundaries(self):
        units = [archive.normalize(x) for x in ['A-12', '', 'A1', '2', 'A&#x20;12']]
        self.assertEqual(archive.positions(units, 'A12'), '1 5')
        self.assertEqual(archive.positions(units, 'A121'), '')

    def test_principal_source_formats(self):
        sources = archive.read(archive.DATA / 'case-sources.csv')
        counts = Counter(r['format'] for r in sources)
        self.assertEqual(counts, {'original': 37, 'flattened PDF': 7,
                                  'web extract': 35, 'transcription': 1})
        for row in sources:
            self.assertEqual(row['format'] == 'transcription', row['source'] == 'T16-B')

    def test_reject_byte_change_and_mislabelled_extract(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            path = folder / 'example.txt'
            path.write_bytes(b'copy')
            h = hashlib.sha256(b'copy').hexdigest()
            row = dict(file=path.name, bytes='4', source_sha256=h, saved_sha256=h, format='original')
            archive.verify_file(folder, row)
            path.write_bytes(b'edit')
            with self.assertRaises(ValueError):
                archive.verify_file(folder, row)
            row['saved_sha256'] = hashlib.sha256(b'edit').hexdigest()
            with self.assertRaises(ValueError):
                archive.verify_file(folder, row)
            row.update(format='web extract', note='Selected text')
            archive.verify_file(folder, row)

    def test_no_source_outside_archive(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaises(ValueError):
                archive.verify_file(folder, {'file': '../elsewhere'})


if __name__ == '__main__':
    unittest.main()
