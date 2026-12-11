"""Offline structural checks for an explicitly unapproved cotton ontology index."""
from collections import Counter
import csv
import gzip
import hashlib
from io import StringIO
from pathlib import Path
import unittest

from import_co358 import EXPECTED_ROWS, INDEX_SHA256, FIELDS, INDEX_FILE, ID_RE


class CommittedIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = gzip.decompress(Path(__file__).with_name(INDEX_FILE).read_bytes())
        cls.digest = hashlib.sha256(raw).hexdigest()
        cls.rows = list(csv.DictReader(StringIO(raw.decode('utf-8')), delimiter='\t'))

    def test_digest_and_shape(self):
        self.assertEqual(self.digest, INDEX_SHA256)
        self.assertEqual(len(self.rows), EXPECTED_ROWS)
        self.assertEqual(tuple(self.rows[0]), FIELDS)

    def test_ids_and_source_row_order(self):
        ids = set()
        for source_row, row in enumerate(self.rows, 2):
            self.assertEqual(int(row['source_row']), source_row)
            for f in ('variable_id', 'trait_id', 'method_id', 'scale_id'):
                self.assertRegex(row[f], ID_RE)
            self.assertNotIn(row['variable_id'], ids)
            ids.add(row['variable_id'])

    def test_status_is_not_approval(self):
        counts = Counter(r['status_bucket'] for r in self.rows)
        self.assertEqual(dict(counts), {'obsolete': 282, 'unspecified': 224,
                                         'source_claimed_standard': 55})
        self.assertNotIn('approved', counts)
        self.assertNotIn('published', counts)
        for r in self.rows:
            if r['status_bucket'] == 'obsolete':
                self.assertEqual(r['variable_status'], 'Obsolete')
            if r['status_bucket'] == 'unspecified':
                self.assertFalse(r['variable_status'])

    def test_relationship_cardinalities(self):
        self.assertEqual(len(set(r['trait_id'] for r in self.rows)), 178)
        self.assertEqual(len(set(r['method_id'] for r in self.rows)), 420)
        self.assertEqual(len(set(r['scale_id'] for r in self.rows)), 186)


if __name__ == '__main__':
    unittest.main()
