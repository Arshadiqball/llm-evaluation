import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_evaluation as m
class T(unittest.TestCase):
    def test_pass_rate(self):
        got = m.evaluate([
            {"answer": "The refund takes five days", "keywords": ["refund", "days"]},
            {"answer": "hello", "keywords": ["refund"]},
        ])
        self.assertEqual(got["pass_rate"], 0.5)
        self.assertEqual(got["misses"], [1])
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.evaluate([])
    def test_missing_keywords(self):
        with self.assertRaises(ValueError):
            m.evaluate([{"answer": "hello", "keywords": []}])
