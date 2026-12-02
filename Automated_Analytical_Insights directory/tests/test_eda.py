import unittest
from pathlib import Path
from eda import profile

class ProfileTests(unittest.TestCase):
    def test_sample(self):
        raw, clean, report = profile(Path(__file__).resolve().parents[1] / 'data/sample.csv')
        self.assertEqual(len(raw), 8)
        self.assertGreater(raw.isna().sum().sum(), 0)
        self.assertEqual(clean.isna().sum().sum(), 0)
        self.assertIn('Duplicate rows: 0', report)
