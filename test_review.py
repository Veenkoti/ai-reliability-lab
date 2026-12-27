import unittest
from review import grade, CASES


class ReviewTests(unittest.TestCase):
    def test_reference_decisions(self):
        labels = "CALCULATION ACCEPT UNSUPPORTED ACCEPT VERDICT ACCEPT CALCULATION ACCEPT"
        self.assertEqual([grade(*row) for row in CASES.values()], labels.split())

    def test_known_gross_still_required(self):
        self.assertEqual(grade(20, 21, None, (None, None, None)), "CALCULATION")

    def test_missing_fee_with_label_only(self):
        self.assertEqual(grade(20, 21, None, (10, None, "profit")), "UNSUPPORTED")
