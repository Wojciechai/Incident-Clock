import unittest
from report import report


class Overlap(unittest.TestCase):
    def test_nested_and_separate(self):
        self.assertEqual(report("incidents.csv"), [("API", 2, 75), ("mail", 1, 10)])
