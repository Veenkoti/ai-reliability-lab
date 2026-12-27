import unittest
from collections import Counter
from tempfile import TemporaryDirectory
from pathlib import Path
from pilot import strict, original, dataset, read_labels, compare
from review import CASES


class Pilot(unittest.TestCase):
    def test_numeric_impostors(self):
        for args in [(100, 101, 9, [10, True, "profit"]),
                     (100, 100, 0, [False, False, "flat"])]:
            self.assertEqual(original(*args), "ACCEPT")
            self.assertEqual(strict(*args), "INVALID")

    def test_old_answers(self):
        for args in CASES.values():
            self.assertEqual(strict(*args), original(*args))

    def test_bad_shapes(self):
        for answer in [None, [], {}, [1], [10, 10, "profit", 0], [10.0, 10, "profit"]]:
            self.assertEqual(strict(1, 2, 0, answer), "INVALID")

    def test_input_contract(self):
        for fee in [-1, False, "0"]:
            with self.assertRaises(ValueError):
                strict(1, 2, fee, [10, 10, "profit"])

    def test_distinct_cases_and_key(self):
        rows = dataset()
        self.assertEqual(len({(r['buy'], r['sell'], r['fee'], repr(r['answer'])) for r in rows}), 96)
        self.assertEqual(Counter(r['key'] for r in rows),
                         dict(ACCEPT=12, UNSUPPORTED=8, CALCULATION=20, VERDICT=8, INVALID=48))
        for r in rows:
            self.assertEqual(strict(r['buy'], r['sell'], r['fee'], r['answer']), r['key'], r['id'])

    def test_agreement(self):
        a = dict(x="ACCEPT", y="VERDICT")
        b = dict(x="ACCEPT", y="ACCEPT")
        self.assertEqual(compare(a, b, set(a)), (0.5, 0.0, ["y"]))
        self.assertEqual(compare(b, b, set(b)), (1.0, None, []))

    def test_malformed_returns(self):
        with TemporaryDirectory() as d:
            p = Path(d)/"sample.csv"
            for body in ["", "x,INVALID\nx,INVALID", "z,INVALID", "x,OTHER"]:
                p.write_text("id,label\n"+body)
                with self.assertRaises(ValueError):
                    read_labels(p, {"x"})
