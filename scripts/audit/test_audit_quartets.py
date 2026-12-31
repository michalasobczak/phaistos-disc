# SPDX-License-Identifier: MIT
"""Deterministic unit tests for scripts/audit/audit_quartets.py.

Run from repository root:
  python3 -B scripts/audit/test_audit_quartets.py
"""

import sys
import unittest
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "audit"))

import find_core  # noqa: E402
import audit_quartets as aq  # noqa: E402


class QuartetAndOrthographyAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.basic_rows = aq.load_tsv(aq.DATA / "basic.tsv")
        cls.add_rows = aq.load_tsv(aq.DATA / "additional.tsv")
        cls.basic_forms = set(cls.basic_rows)
        cls.lb_forms = {f for f, r in cls.basic_rows.items() if int(r["linear_b"]) > 0}
        cls.expanded_forms = cls.basic_forms | set(cls.add_rows)
        cls.basic_idx = aq.WordIndex(cls.basic_forms)
        cls.lb_idx = aq.WordIndex(cls.lb_forms)
        cls.exp_idx = aq.WordIndex(cls.expanded_forms)
        cls.intact_r2c, cls.intact_c2r, cls.seq_r2c, cls.seq_c2r = aq.build_sequence_maps()
        cls.all_quads_c2r = [
            q for q in combinations(cls.seq_c2r.keys(), 4)
            if len(set().union(*q)) <= 9 and aq.is_connected(list(q))
        ]

    def test_core_transcription_matches_find_core(self):
        for group, stamps_str in find_core.RIM_TO_CENTER.items():
            expected = tuple(int(s) for s in stamps_str)
            self.assertEqual(aq.DISC_RIM_TO_CENTER[group], expected)
        self.assertEqual(len(aq.DISC_RIM_TO_CENTER), 61)
        self.assertEqual(len(self.intact_c2r), 60)
        self.assertEqual(len(self.seq_c2r), 52)
        self.assertEqual(len(self.all_quads_c2r), 5264)

    def test_solver_parity_with_find_core(self):
        core_c2r = {g: self.intact_c2r[g] for g in aq.POSEIDON_CORE_GROUPS}
        core_r2c = {g: self.intact_r2c[g] for g in aq.POSEIDON_CORE_GROUPS}
        for widx, expected_c2r, expected_r2c in (
            (self.basic_idx, [425, 80, 11, 1], [425, 96, 46, 0]),
            (self.exp_idx, [520, 108, 18, 1], [520, 132, 75, 0]),
        ):
            pc, pr = {}, {}
            got_c, got_r = [], []
            for g in aq.POSEIDON_CORE_GROUPS:
                pc[g] = core_c2r[g]
                pr[g] = core_r2c[g]
                sols_c = aq.solve_csp(pc, widx)
                got_c.append(len(sols_c))
                got_r.append(len(aq.solve_csp(pr, widx)))
            self.assertEqual(got_c, expected_c2r)
            self.assertEqual(got_r, expected_r2c)
            self.assertEqual(sols_c, [aq.POSEIDON_CORE_KEY])

    def test_poseidon_zero_free_parameter_direct_predictions(self):
        preds = aq.direct_predictions(
            {self.intact_c2r[g] for g in aq.POSEIDON_CORE_GROUPS},
            aq.POSEIDON_CORE_KEY,
            self.seq_c2r,
            self.basic_forms,
            self.expanded_forms,
        )
        self.assertEqual(
            [(p["groups"], p["reading"], p["in_basic"], p["in_expanded"]) for p in preds],
            [
                (["A26"], "SI-DA-I-JO", False, False),
                (["A30"], "SI-DA", False, False),
                (["B30"], "E-RE", False, True),
            ],
        )

    def test_matched_a1_b8_36_quartets(self):
        res = aq.run_a1_b8_comparison(
            self.all_quads_c2r, self.intact_c2r, self.seq_c2r,
            self.basic_idx, self.lb_idx, self.exp_idx,
            self.basic_forms, self.expanded_forms,
        )
        self.assertEqual(res["total_eligible"], 36)
        summary = {
            tuple(r["other_two"]): (r["basic_solutions"], r["lb_solutions"], r["expanded_solutions"])
            for r in res["unique_in_basic"]
        }
        self.assertEqual(
            summary,
            {
                ("A6", "B24"): (1, 1, 1),
                ("A16", "A26"): (1, 1, 2),
                ("A30", "B25"): (1, 1, 13),
            },
        )

    def test_dictionary_b11_ablations_and_epigraphy(self):
        res = aq.run_dictionary_and_epigraphy_audit(
            self.basic_rows, self.add_rows,
            self.intact_r2c, self.intact_c2r, self.seq_r2c, self.basic_idx,
        )
        d = res["dictionary"]
        self.assertEqual(d["basic_total"], 3652)
        self.assertEqual(d["basic_lb_only"], 3293)
        self.assertEqual(d["basic_la_only"], 341)
        self.assertEqual(d["basic_shared"], 18)
        self.assertEqual(d["basic_hapax"], 2495)
        self.assertEqual(d["non_hapax_combined"], 1157)
        self.assertEqual(d["non_hapax_lb"], 1074)

        b11 = res["b11_progression_with_core"]
        self.assertEqual((b11["core_only"], b11["core_plus_ra"], b11["core_plus_ra_ro"]), (97, 5, 1))

        p = res["published_61_breakdown"]
        self.assertEqual(p["matched_basic_groups"], 23)
        self.assertEqual(p["matched_basic_distinct"], 20)
        self.assertEqual(p["matched_expanded_only_groups"], 1)
        self.assertEqual(p["complete_unmatched_groups"], 21)
        self.assertEqual(p["partially_unassigned_groups"], 15)
        self.assertEqual(p["damaged_groups"], 1)
        self.assertEqual(p["matched_basic_distinct_la_only"], ["PA-RO-SU", "SI-MI-TA"])
        self.assertEqual(len(p["surviving_non_hapax_lb_groups"]), 8)
        self.assertEqual(p["poseidon_core_solutions_in_non_hapax_combined"], 0)
        self.assertEqual(p["poseidon_core_solutions_in_non_hapax_lb"], 0)

        e = res["epigraphy"]
        self.assertEqual((e["pd02_total"], e["pd02_initial_rim_to_center"], e["pd02_12_initial_rim_to_center"]), (19, 19, 13))
        self.assertEqual((e["dedup_unsuffixed_45_07_31_26"], e["dedup_unsuffixed_stroked"]), (4, 4))
        self.assertEqual((e["dedup_suffixed_12_35"], e["dedup_suffixed_stroked"]), (4, 0))

    def test_combined_vs_lb_ablation_separation(self):
        # Synthetic fixture where the 4 Poseidon core words have linear_a=1, linear_b=1
        # (passes combined >= 2, fails linear_b >= 2).
        synth_basic = {
            "PO-SI-DA-I-JO": {"form": "PO-SI-DA-I-JO", "linear_a": "1", "linear_b": "1"},
            "PO-SI-DA-E-JA": {"form": "PO-SI-DA-E-JA", "linear_a": "1", "linear_b": "1"},
            "I-E-RE-U":      {"form": "I-E-RE-U",      "linear_a": "1", "linear_b": "1"},
            "E-RE-E":        {"form": "E-RE-E",        "linear_a": "1", "linear_b": "1"},
        }
        res = aq.run_dictionary_and_epigraphy_audit(
            synth_basic, {},
            self.intact_r2c, self.intact_c2r, self.seq_r2c, aq.WordIndex(set(synth_basic)),
        )
        p = res["published_61_breakdown"]
        self.assertEqual(p["poseidon_core_solutions_in_non_hapax_combined"], 1)
        self.assertEqual(p["poseidon_core_solutions_in_non_hapax_lb"], 0)

    def test_mycenaean_orthography_checks(self):
        ortho = aq.run_orthography_audit(self.basic_rows)
        self.assertEqual(ortho["lb_basic_total"], 3311)
        for bg in ("U-U", "U-I", "A2-U", "O-E", "PU-U", "PO-E"):
            self.assertEqual(ortho["bigram_checks"][bg]["lb_basic_count"], 0)
            self.assertGreater(len(ortho["bigram_checks"][bg]["disc_groups"]), 0)
        self.assertEqual(ortho["suffix_checks"]["-I-JO"]["lb_basic_count"], 20)
        self.assertEqual(ortho["suffix_checks"]["-I-JO"]["disc_count"], 13)
        self.assertEqual(ortho["suffix_checks"]["-SU-I-JO"]["lb_basic_count"], 0)
        self.assertEqual(ortho["suffix_checks"]["-SU-I-JO"]["disc_count"], 3)
        self.assertEqual(ortho["greek_specific_doublet_impressions"], {"25=A2": 7, "28=PU2": 2})
        self.assertEqual(ortho["priest_glide_variants"], {"I-E-RE-U": 2, "I-JE-RE-U": 4, "I-E-RE-JA": 0, "I-JE-RE-JA": 14})
        self.assertEqual(ortho["poseidon_stem_variants"]["PO-SE-DA-O-NE"], 13)
        self.assertEqual(ortho["poseidon_stem_variants"]["PO-SI-DA-I-JO"], 1)

    def test_csp_limit_and_conflict_handling(self):
        widx = aq.WordIndex({"A-B-A", "A-A-A", "A-B-C", "B-A", "C-D", "B-D", "B-E", "B-F"})
        groups = {"X": (1, 2, 1), "Y": (2, 3)}
        all_sols = aq.solve_csp(groups, widx)
        lim2_sols = aq.solve_csp(groups, widx, limit=2)
        lim1_sols = aq.solve_csp(groups, widx, limit=1)
        self.assertEqual(len(all_sols), 3)
        self.assertEqual(len(lim2_sols), 2)
        self.assertEqual(len(lim1_sols), 1)
        self.assertEqual(lim2_sols, all_sols[:2])
        self.assertEqual(lim1_sols, all_sols[:1])
        # Non-injective initial key must be rejected immediately
        self.assertEqual(aq.solve_csp(groups, widx, initial_key={1: "A", 3: "A"}), [])


if __name__ == "__main__":
    unittest.main()
