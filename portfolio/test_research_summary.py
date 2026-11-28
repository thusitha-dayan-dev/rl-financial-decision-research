"""Public summary verifies intact artifacts and rejects tampered/missing paths."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from research_summary import load_summary, verify


class SummaryChecks(unittest.TestCase):
    def test_published_evidence(self):
        self.assertEqual(verify(load_summary(), Path(__file__).resolve().parents[1]), [])

    def test_missing_changed_and_outside_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'report.md'
            source.write_bytes(b'original')
            summary = {'evidence': [{'path': 'report.md', 'sha256': hashlib.sha256(b'original').hexdigest()}]}
            self.assertEqual(verify(summary, root), [])
            source.write_bytes(b'changed')
            self.assertTrue(verify(summary, root)[0].startswith('Changed'))
            source.unlink()
            self.assertTrue(verify(summary, root)[0].startswith('Missing'))
            summary['evidence'][0]['path'] = '../outside.md'
            self.assertTrue(verify(summary, root)[0].startswith('Outside'))


if __name__ == '__main__':
    unittest.main()
