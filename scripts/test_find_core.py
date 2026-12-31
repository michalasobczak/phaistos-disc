# SPDX-License-Identifier: MIT
"""Regression tests for the four-group search. Run with python3 -B scripts/test_find_core.py."""

import unittest

from find_core import DATA, RIM_TO_CENTER, index_words, read_forms, solve


CENTER_TO_RIM = {g: stamps[::-1] for g, stamps in RIM_TO_CENTER.items()}


def readings(keys):
    return [tuple("-".join(key[s] for s in group) for group in CENTER_TO_RIM.values())
            for key in keys]


class FourGroupSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.basic = read_forms(DATA / "basic.tsv")
        cls.additional = read_forms(DATA / "additional.tsv")
        cls.expanded = cls.basic | cls.additional

    def test_dictionary_partition(self):
        self.assertEqual(len(self.basic), 3652)
        self.assertEqual(len(self.additional), 1659)
        self.assertTrue(self.basic.isdisjoint(self.additional))
        self.assertIn("E-RE", self.additional)
        self.assertIn("E-RE-E", self.basic)

    def test_all_prefixes_and_directions(self):
        for forms, groups, counts, visits in (
            (self.basic, CENTER_TO_RIM, [425, 80, 11, 1], 26),
            (self.expanded, CENTER_TO_RIM, [520, 108, 18, 1], 77),
            (self.basic, RIM_TO_CENTER, [425, 96, 46, 0], 63),
            (self.expanded, RIM_TO_CENTER, [520, 132, 75, 0], 133),
        ):
            with self.subTest(forms=len(forms), direction=groups["A1"]):
                words = index_words(forms)
                prefix = {}
                for group, expected in zip(groups, counts):
                    prefix[group] = groups[group]
                    keys, steps = solve(prefix, words)
                    self.assertEqual(len(keys), expected)
                self.assertEqual(steps, visits)
                if counts[-1]:
                    self.assertEqual(readings(keys), [
                        ("PO-SI-DA-I-JO", "PO-SI-DA-E-JA", "I-E-RE-U", "E-RE-E")
                    ])
                    self.assertEqual(len(keys[0]), 9)
                    self.assertEqual(len(set(keys[0].values())), 9)

    def test_no_solution_when_a_required_spelling_is_removed(self):
        reduced = self.expanded - {"E-RE-E"}
        keys, _ = solve(CENTER_TO_RIM, index_words(reduced))
        self.assertEqual(keys, [])

    def test_a_hypothetical_spelling_allows_a_second_solution(self):
        # The article's counterexample. Change only an in-memory copy.
        self.assertNotIn("TA-RA-TA", self.expanded)
        keys, _ = solve(CENTER_TO_RIM, index_words(self.basic | {"TA-RA-TA"}))
        self.assertEqual(len(keys), 2)
        self.assertIn(("PE-RI-QO-TE-JO", "PE-RI-QO-TA-O", "TE-TA-RA-NE", "TA-RA-TA"),
                      readings(keys))

    def test_repeated_stamps_and_cross_group_conflicts(self):
        groups = {"X": ("01", "02", "01"), "Y": ("02", "03")}
        words = index_words({"A-B-A", "A-A-A", "A-B-C", "B-A", "C-D", "B-D"})
        keys, _ = solve(groups, words)
        self.assertEqual(keys, [{"01": "A", "02": "B", "03": "D"}])


if __name__ == "__main__":
    unittest.main()
