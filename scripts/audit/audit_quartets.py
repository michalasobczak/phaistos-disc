#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Reproducible quartet-enumeration, direct-prediction, and Mycenaean orthography audit.

Runs offline using only the Python standard library and the repository's own
data/basic.tsv and data/additional.tsv files. Zero heuristics and deterministic
sorted iteration throughout.

Usage:
  python3 scripts/audit/audit_quartets.py --quick
  python3 scripts/audit/audit_quartets.py --full --out audit_results.json
"""

import argparse
import csv
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"

# Canonical 61-group Phaistos Disc transcription (rim -> center),
# matching scripts/find_core.py and README.md §5 (0 marks damaged A8).
DISC_RIM_TO_CENTER = {
    "A1":  (2, 12, 13, 1, 18),
    "A2":  (24, 40, 12),
    "A3":  (29, 45, 7),
    "A4":  (29, 29, 34),
    "A5":  (2, 12, 4, 40, 33),
    "A6":  (27, 45, 7, 12),
    "A7":  (27, 44, 8),
    "A8":  (2, 12, 6, 18, 0),
    "A9":  (31, 26, 35),
    "A10": (2, 12, 41, 19, 35),
    "A11": (1, 41, 40, 7),
    "A12": (2, 12, 32, 23, 38),
    "A13": (39, 11),
    "A14": (2, 27, 25, 10, 23, 18),
    "A15": (28, 1),
    "A16": (2, 12, 31, 26),
    "A17": (2, 12, 27, 27, 35, 37, 21),
    "A18": (33, 23),
    "A19": (2, 12, 31, 26),
    "A20": (2, 27, 25, 10, 23, 18),
    "A21": (28, 1),
    "A22": (2, 12, 31, 26),
    "A23": (2, 12, 27, 14, 32, 18, 27),
    "A24": (6, 18, 17, 19),
    "A25": (31, 26, 12),
    "A26": (2, 12, 13, 1),
    "A27": (23, 19, 35),
    "A28": (10, 3, 38),
    "A29": (2, 12, 27, 27, 35, 37, 21),
    "A30": (13, 1),
    "A31": (10, 3, 38),
    "B1":  (2, 12, 22, 40, 7),
    "B2":  (27, 45, 7, 35),
    "B3":  (2, 37, 23, 5),
    "B4":  (22, 25, 27),
    "B5":  (33, 24, 20, 12),
    "B6":  (16, 23, 18, 43),
    "B7":  (13, 1, 39, 33),
    "B8":  (15, 7, 13, 1, 18),
    "B9":  (22, 37, 42, 25),
    "B10": (7, 24, 40, 35),
    "B11": (2, 26, 36, 40),
    "B12": (27, 25, 38, 1),
    "B13": (29, 24, 24, 20, 35),
    "B14": (16, 14, 18),
    "B15": (29, 33, 1),
    "B16": (6, 35, 32, 39, 33),
    "B17": (2, 9, 27, 1),
    "B18": (29, 36, 7, 8),
    "B19": (29, 8, 13),
    "B20": (29, 45, 7),
    "B21": (22, 29, 36, 7, 8),
    "B22": (27, 34, 23, 25),
    "B23": (7, 18, 35),
    "B24": (7, 45, 7),
    "B25": (7, 23, 18, 24),
    "B26": (22, 29, 36, 7, 8),
    "B27": (9, 30, 39, 18, 7),
    "B28": (2, 6, 35, 23, 7),
    "B29": (29, 34, 23, 25),
    "B30": (45, 7),
}

# Standard 18 oblique-stroke groups (A24 is treated as disputed in the repo's 17-stroke analyses).
STROKED_GROUPS_18 = {
    "A1", "A3", "A12", "A15", "A16", "A19", "A21", "A22", "A24", "A27",
    "B3", "B6", "B18", "B20", "B21", "B24", "B26", "B30",
}

# The 37-sign key from README.md §7 (figures/syllables.png).
PUBLISHED_KEY = {
    1: "SI",  2: "JO",  3: "SO",  6: "DE",  7: "E",   8: "O",   9: "WE",
    10: "MO", 11: "TO", 12: "I",  13: "DA", 14: "MA", 15: "JA", 16: "KO",
    17: "RI", 18: "PO", 19: "TI", 22: "TE", 23: "SA", 25: "A2", 26: "RO",
    27: "U",  28: "PU2", 29: "TA", 30: "NE", 31: "SU", 33: "MI", 34: "PU",
    35: "PA", 36: "KU", 37: "WO", 38: "DO", 39: "ME", 40: "RA", 42: "RU",
    44: "KE", 45: "RE",
}

POSEIDON_CORE_GROUPS = ("A1", "B8", "A6", "B24")
POSEIDON_CORE_STAMPS = {1, 2, 7, 12, 13, 15, 18, 27, 45}
POSEIDON_CORE_KEY = {s: PUBLISHED_KEY[s] for s in sorted(POSEIDON_CORE_STAMPS)}

# Unattested Linear B bigrams/suffixes observed in the §5 center-to-rim readings.
ORTHOGRAPHIC_PROBE_BIGRAMS = ("U-U", "U-I", "A2-U", "O-E", "PU-U", "PO-E")
ORTHOGRAPHIC_PROBE_SUFFIXES = ("-U-I-JO", "-SU-I-JO", "-DE-I-JO", "-DA-I-JO", "-I-JO")


def load_tsv(path):
    """Load a dictionary TSV into a form -> row dict."""
    rows = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            rows[row["form"]] = row
    return rows


def pattern(sequence):
    """Return the first-occurrence index pattern of a sequence, e.g. (0, 1, 0)."""
    return tuple(sequence.index(item) for item in sequence)


class WordIndex:
    """Inverted positional index over syllable-split spellings for fast exact CSP solving."""

    def __init__(self, forms):
        self.by_pat = defaultdict(list)
        self.pos_idx = defaultdict(set)
        for form in sorted(set(forms)):
            labels = tuple(form.split("-"))
            pat = pattern(labels)
            idx = len(self.by_pat[pat])
            self.by_pat[pat].append(labels)
            for pos, lbl in enumerate(labels):
                self.pos_idx[(pat, pos, lbl)].add(idx)

    def get(self, pat):
        return self.by_pat.get(pat, [])


def solve_csp(groups, widx, initial_key=None, limit=None):
    """Exact MRV backtracking solver matching scripts/find_core.py semantics.

    Supports an optional `initial_key` and optional `limit` (e.g. `limit=2`
    to test uniqueness without enumerating thousands of non-unique solutions).
    """
    key0 = dict(initial_key or {})
    used0 = set(key0.values())
    if len(used0) != len(key0):
        return []
    pats = {g: pattern(s) for g, s in groups.items()}
    g_pos_stamps = {g: list(enumerate(stamps)) for g, stamps in groups.items()}

    def filter_dom(g, cur_set, key, used):
        pat = pats[g]
        words = widx.by_pat.get(pat)
        if not words:
            return set()
        cand = cur_set
        for pos, s in g_pos_stamps[g]:
            if s in key:
                matched = widx.pos_idx.get((pat, pos, key[s]))
                if not matched:
                    return set()
                cand = matched if cand is None else (cand & matched)
                if not cand:
                    return set()
        if cand is None:
            if not used:
                return set(range(len(words)))
            cand_iter = range(len(words))
        else:
            cand_iter = cand
        out = set()
        for i in cand_iter:
            w = words[i]
            if all(s in key or w[pos] not in used for pos, s in g_pos_stamps[g]):
                out.add(i)
        return out

    init_domains = {}
    for g in groups:
        dom = filter_dom(g, None, key0, used0)
        if not dom:
            return []
        init_domains[g] = dom

    solutions = []

    def visit(remaining, key, used):
        if limit is not None and len(solutions) >= limit:
            return
        if not remaining:
            solutions.append(key)
            return
        name = min(remaining, key=lambda g: (len(remaining[g]), g))
        stamps = groups[name]
        words = widx.by_pat[pats[name]]
        for idx in sorted(remaining[name]):
            lbls = words[idx]
            ext_key = dict(key)
            for s, l in zip(stamps, lbls):
                ext_key[s] = l
            ext_used = set(ext_key.values())
            rest = {}
            dead = False
            for g, dom in remaining.items():
                if g == name:
                    continue
                ndom = filter_dom(g, dom, ext_key, ext_used)
                if not ndom:
                    dead = True
                    break
                rest[g] = ndom
            if not dead:
                visit(rest, ext_key, ext_used)
                if limit is not None and len(solutions) >= limit:
                    return

    visit(init_domains, key0, used0)
    return solutions


def is_connected(seqs):
    """Return True if all sequences form a single connected component via shared stamps."""
    sets = [set(s) for s in seqs]
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(len(seqs)):
            if j not in seen and (sets[i] & sets[j]):
                seen.add(j)
                stack.append(j)
    return len(seen) == len(seqs)


def build_sequence_maps():
    """Return intact group maps and distinct-sequence -> group-list maps for both directions."""
    intact_r2c = {g: seq for g, seq in DISC_RIM_TO_CENTER.items() if 0 not in seq}
    intact_c2r = {g: seq[::-1] for g, seq in intact_r2c.items()}
    seq_to_groups_c2r = defaultdict(list)
    seq_to_groups_r2c = defaultdict(list)
    for g, seq in intact_c2r.items():
        seq_to_groups_c2r[seq].append(g)
    for g, seq in intact_r2c.items():
        seq_to_groups_r2c[seq].append(g)
    return intact_r2c, intact_c2r, dict(seq_to_groups_r2c), dict(seq_to_groups_c2r)


def direct_predictions(core_seqs, key, seq_to_groups, basic_forms, expanded_forms):
    """Check every remaining distinct intact sequence fully covered by `key` with zero new stamps."""
    preds = []
    for seq, grp_names in sorted(seq_to_groups.items(), key=lambda kv: kv[1][0]):
        if seq in core_seqs:
            continue
        if all(s in key for s in seq):
            reading = "-".join(key[s] for s in seq)
            preds.append({
                "groups": grp_names,
                "reading": reading,
                "in_basic": reading in basic_forms,
                "in_expanded": reading in expanded_forms,
            })
    return preds


def run_a1_b8_comparison(all_quads_c2r, intact_c2r, seq_to_groups_c2r, basic_idx, lb_idx, exp_idx, basic_forms, expanded_forms):
    """Exact comparison across all 36 connected 9-stamp quartets containing A1 and B8."""
    s_a1 = intact_c2r["A1"]
    s_b8 = intact_c2r["B8"]
    eligible = [q for q in all_quads_c2r if s_a1 in q and s_b8 in q and len(set().union(*q)) == 9]
    rows = []
    for q in eligible:
        sub = {seq_to_groups_c2r[s][0]: s for s in q}
        sols_b = solve_csp(sub, basic_idx)
        if len(sols_b) == 1:
            k = sols_b[0]
            sols_lb = solve_csp(sub, lb_idx)
            sols_exp = solve_csp(sub, exp_idx)
            dp = direct_predictions(set(q), k, seq_to_groups_c2r, basic_forms, expanded_forms)
            rows.append({
                "groups": sorted(sub.keys()),
                "other_two": sorted(g for g in sub if g not in ("A1", "B8")),
                "readings": {g: "-".join(k[x] for x in s) for g, s in sub.items()},
                "basic_solutions": len(sols_b),
                "lb_solutions": len(sols_lb),
                "expanded_solutions": len(sols_exp),
                "direct_predictions": dp,
            })
    return {"total_eligible": len(eligible), "unique_in_basic": rows}


def run_orthography_audit(basic_rows):
    """Check Mycenaean Linear B orthographic properties of the §5 readings against basic.tsv."""
    lb_rows = {f: r for f, r in basic_rows.items() if int(r["linear_b"]) > 0}
    lb_forms = sorted(lb_rows.keys())

    # Render all 61 groups under PUBLISHED_KEY (center-to-rim)
    rendered_61 = {}
    for g, seq_r2c in DISC_RIM_TO_CENTER.items():
        seq = seq_r2c[::-1]
        rendered_61[g] = "-".join("□" if s == 0 else PUBLISHED_KEY.get(s, "?") for s in seq)

    # Check specific zero-attestation / rare Linear B bigrams present in §5 readings
    bigram_counts = {}
    for bg in ORTHOGRAPHIC_PROBE_BIGRAMS:
        a, b = bg.split("-")
        lb_hits = [
            w for w in lb_forms
            if any(x == a and y == b for x, y in zip(w.split("-"), w.split("-")[1:]))
        ]
        disc_hits = [
            f"{g}:{w}" for g, w in rendered_61.items()
            if any(x == a and y == b for x, y in zip(w.split("-"), w.split("-")[1:]))
        ]
        bigram_counts[bg] = {
            "lb_basic_count": len(lb_hits),
            "disc_groups": disc_hits,
        }

    suffix_counts = {}
    for suf in ORTHOGRAPHIC_PROBE_SUFFIXES:
        lb_hits = [w for w in lb_forms if w.endswith(suf)]
        disc_hits = [f"{g}:{w}" for g, w in rendered_61.items() if w.endswith(suf)]
        suffix_counts[suf] = {
            "lb_basic_count": len(lb_hits),
            "lb_basic_pct": round(100.0 * len(lb_hits) / len(lb_forms), 2),
            "disc_count": len(disc_hits),
            "disc_pct": round(100.0 * len(disc_hits) / len(rendered_61), 2),
            "disc_groups": disc_hits,
        }

    glide_variants = {
        form: int(lb_rows[form]["linear_b"]) if form in lb_rows else 0
        for form in ("I-E-RE-U", "I-JE-RE-U", "I-E-RE-JA", "I-JE-RE-JA")
    }
    poseidon_variants = {
        form: int(lb_rows[form]["linear_b"])
        for form in lb_forms
        if form.startswith(("PO-SE-DA", "PO-SI-DA"))
    }
    doublet_stamps_on_disc = {
        "25=A2": sum(seq.count(25) for seq in DISC_RIM_TO_CENTER.values()),
        "28=PU2": sum(seq.count(28) for seq in DISC_RIM_TO_CENTER.values()),
    }

    return {
        "lb_basic_total": len(lb_forms),
        "bigram_checks": bigram_counts,
        "suffix_checks": suffix_counts,
        "priest_glide_variants": glide_variants,
        "poseidon_stem_variants": poseidon_variants,
        "greek_specific_doublet_impressions": doublet_stamps_on_disc,
    }


def run_dictionary_and_epigraphy_audit(basic_rows, add_rows, intact_r2c, intact_c2r, seq_to_groups_r2c, basic_idx):
    """Exact dictionary breakdown, B11 progression, ablations, and epigraphic counts."""
    basic_forms = set(basic_rows)
    expanded_forms = basic_forms | set(add_rows)
    la_only = {f for f, r in basic_rows.items() if int(r["linear_a"]) > 0 and int(r["linear_b"]) == 0}
    lb_only = {f for f, r in basic_rows.items() if int(r["linear_b"]) > 0 and int(r["linear_a"]) == 0}
    shared = {f for f, r in basic_rows.items() if int(r["linear_a"]) > 0 and int(r["linear_b"]) > 0}
    lb_inclusive = lb_only | shared
    hapax_basic = {f for f, r in basic_rows.items() if int(r["linear_a"]) + int(r["linear_b"]) == 1}
    non_hapax_combined = {f for f, r in basic_rows.items() if int(r["linear_a"]) + int(r["linear_b"]) >= 2}
    non_hapax_lb = {f for f, r in basic_rows.items() if int(r["linear_b"]) >= 2}

    matched_basic = []
    matched_expanded_only = []
    complete_unmatched = []
    partial_unassigned = []
    damaged = []
    for g, seq_r2c in DISC_RIM_TO_CENTER.items():
        seq = seq_r2c[::-1]
        if 0 in seq:
            damaged.append(g)
        elif any(s not in PUBLISHED_KEY for s in seq):
            partial_unassigned.append(g)
        else:
            w = "-".join(PUBLISHED_KEY[s] for s in seq)
            if w in basic_forms:
                matched_basic.append((g, w))
            elif w in expanded_forms:
                matched_expanded_only.append((g, w))
            else:
                complete_unmatched.append((g, w))

    # B11 constraint progression with core values enforced
    b11_seq = intact_c2r["B11"]
    b11_core = solve_csp({"B11": b11_seq}, basic_idx, initial_key=POSEIDON_CORE_KEY)
    b11_ra = solve_csp({"B11": b11_seq}, basic_idx, initial_key={**POSEIDON_CORE_KEY, 40: "RA"})
    b11_ra_ro = solve_csp({"B11": b11_seq}, basic_idx, initial_key={**POSEIDON_CORE_KEY, 40: "RA", 26: "RO"})
    b11_ra_words = sorted("-".join(k[s] for s in b11_seq) for k in b11_ra)

    # Core survival under both count >= 2 filters (computed separately)
    core_groups_c2r = {g: intact_c2r[g] for g in POSEIDON_CORE_GROUPS}
    core_non_hapax_combined_sols = solve_csp(core_groups_c2r, WordIndex(non_hapax_combined))
    core_non_hapax_lb_sols = solve_csp(core_groups_c2r, WordIndex(non_hapax_lb))

    # Distinct matched hapax stats
    distinct_matched = sorted({w for _, w in matched_basic})
    distinct_matched_hapax = [w for w in distinct_matched if w in hapax_basic]
    distinct_matched_la_only = [w for w in distinct_matched if w in la_only]

    # Epigraphic checks (rim-to-center)
    pd02_total = sum(seq.count(2) for seq in DISC_RIM_TO_CENTER.values())
    pd02_init = sum(1 for seq in DISC_RIM_TO_CENTER.values() if seq[0] == 2)
    pd02_12_init = sum(1 for seq in DISC_RIM_TO_CENTER.values() if len(seq) >= 2 and seq[:2] == (2, 12))
    unsuf_seqs = sorted({s for s in intact_r2c.values() if s[-2:] in ((45, 7), (31, 26))})
    suf_seqs = sorted({
        s for s in intact_r2c.values()
        if len(s) >= 3 and s[-3:-1] in ((45, 7), (31, 26)) and s[-1] in (12, 35)
    })
    unsuf_stroked = sum(1 for s in unsuf_seqs if all(g in STROKED_GROUPS_18 for g in seq_to_groups_r2c[s]))
    suf_stroked = sum(1 for s in suf_seqs if any(g in STROKED_GROUPS_18 for g in seq_to_groups_r2c[s]))

    return {
        "dictionary": {
            "basic_total": len(basic_rows),
            "additional_total": len(add_rows),
            "expanded_total": len(expanded_forms),
            "basic_lb_only": len(lb_only),
            "basic_la_only": len(la_only),
            "basic_shared": len(shared),
            "basic_lb_inclusive": len(lb_inclusive),
            "basic_hapax": len(hapax_basic),
            "basic_hapax_pct": round(100.0 * len(hapax_basic) / len(basic_rows), 2),
            "non_hapax_combined": len(non_hapax_combined),
            "non_hapax_lb": len(non_hapax_lb),
        },
        "published_61_breakdown": {
            "matched_basic_groups": len(matched_basic),
            "matched_basic_distinct": len(distinct_matched),
            "matched_basic_distinct_hapax": len(distinct_matched_hapax),
            "matched_basic_distinct_la_only": distinct_matched_la_only,
            "matched_expanded_only_groups": len(matched_expanded_only),
            "complete_unmatched_groups": len(complete_unmatched),
            "partially_unassigned_groups": len(partial_unassigned),
            "damaged_groups": len(damaged),
            "surviving_lb_only_groups": len([1 for _, w in matched_basic if w in lb_inclusive]),
            "surviving_lb_only_distinct": len({w for _, w in matched_basic if w in lb_inclusive}),
            "surviving_non_hapax_lb_groups": sorted(f"{g}:{w}" for g, w in matched_basic if w in non_hapax_lb),
            "poseidon_core_solutions_in_non_hapax_combined": len(core_non_hapax_combined_sols),
            "poseidon_core_solutions_in_non_hapax_lb": len(core_non_hapax_lb_sols),
        },
        "b11_progression_with_core": {
            "core_only": len(b11_core),
            "core_plus_ra": len(b11_ra),
            "core_plus_ra_words": b11_ra_words,
            "core_plus_ra_ro": len(b11_ra_ro),
        },
        "epigraphy": {
            "pd02_total": pd02_total,
            "pd02_initial_rim_to_center": pd02_init,
            "pd02_12_initial_rim_to_center": pd02_12_init,
            "dedup_unsuffixed_45_07_31_26": len(unsuf_seqs),
            "dedup_unsuffixed_stroked": unsuf_stroked,
            "dedup_suffixed_12_35": len(suf_seqs),
            "dedup_suffixed_stroked": suf_stroked,
        },
    }


def enumerate_all_quartets(quads, seq_to_groups, widx, basic_forms, expanded_forms, check_exp_idx=None):
    """Exact enumeration of unique quartets across all structurally eligible connected subsets."""
    pattern_eligible = 0
    ge1 = 0
    uniques = []
    stays_unique_exp = 0
    for q in quads:
        if not all(widx.get(pattern(s)) for s in q):
            continue
        pattern_eligible += 1
        sub = {seq_to_groups[s][0]: s for s in q}
        sols = solve_csp(sub, widx, limit=2)
        if sols:
            ge1 += 1
            if len(sols) == 1:
                k = sols[0]
                exp_unique = None
                if check_exp_idx is not None:
                    exp_sols = solve_csp(sub, check_exp_idx, limit=2)
                    exp_unique = len(exp_sols) == 1
                    if exp_unique:
                        stays_unique_exp += 1
                dp = direct_predictions(set(q), k, seq_to_groups, basic_forms, expanded_forms)
                uniques.append({
                    "groups": [seq_to_groups[s][0] for s in q],
                    "n_stamps": len(set().union(*q)),
                    "readings": {seq_to_groups[s][0]: "-".join(k[x] for x in s) for s in q},
                    "stays_unique_in_expanded": exp_unique,
                    "direct_pred_count": len(dp),
                    "direct_pred_basic_hits": sum(1 for d in dp if d["in_basic"]),
                    "direct_predictions": dp,
                })
    return {
        "structurally_eligible": len(quads),
        "after_pattern_filter": pattern_eligible,
        "ge1_solution": ge1,
        "unique_count": len(uniques),
        "unique_pct_of_all": round(100.0 * len(uniques) / len(quads), 2),
        "stays_unique_in_expanded": stays_unique_exp if check_exp_idx is not None else None,
        "uniques_with_ge1_direct_prediction": sum(1 for u in uniques if u["direct_pred_count"] > 0),
        "uniques_with_ge1_direct_basic_hit": sum(1 for u in uniques if u["direct_pred_basic_hits"] > 0),
        "uniques": uniques,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DATA, help="Path to repository data/ directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Skip full 5,264-quartet enumeration (~1s runtime)")
    mode.add_argument("--full", action="store_true", help="Include full 5,264-quartet enumeration across all dictionaries (default)")
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON output path")
    args = parser.parse_args()
    run_full = not args.quick

    basic_rows = load_tsv(args.data_dir / "basic.tsv")
    add_rows = load_tsv(args.data_dir / "additional.tsv")
    basic_forms = set(basic_rows)
    lb_forms = {f for f, r in basic_rows.items() if int(r["linear_b"]) > 0}
    expanded_forms = basic_forms | set(add_rows)

    basic_idx = WordIndex(basic_forms)
    lb_idx = WordIndex(lb_forms)
    exp_idx = WordIndex(expanded_forms)

    intact_r2c, intact_c2r, seq_to_groups_r2c, seq_to_groups_c2r = build_sequence_maps()
    all_quads_c2r = [
        q for q in combinations(seq_to_groups_c2r.keys(), 4)
        if len(set().union(*q)) <= 9 and is_connected(list(q))
    ]
    all_quads_r2c = [
        q for q in combinations(seq_to_groups_r2c.keys(), 4)
        if len(set().union(*q)) <= 9 and is_connected(list(q))
    ]

    poseidon_dp = direct_predictions(
        {intact_c2r[g] for g in POSEIDON_CORE_GROUPS},
        POSEIDON_CORE_KEY,
        seq_to_groups_c2r,
        basic_forms,
        expanded_forms,
    )
    a1_b8 = run_a1_b8_comparison(
        all_quads_c2r, intact_c2r, seq_to_groups_c2r,
        basic_idx, lb_idx, exp_idx, basic_forms, expanded_forms,
    )
    dict_epi = run_dictionary_and_epigraphy_audit(
        basic_rows, add_rows, intact_r2c, intact_c2r, seq_to_groups_r2c, basic_idx,
    )
    ortho = run_orthography_audit(basic_rows)

    report = {
        "structurally_eligible_connected_le9_quartets": len(all_quads_c2r),
        "poseidon_direct_predictions": poseidon_dp,
        "matched_a1_b8_9stamps": a1_b8,
        "dictionary_and_epigraphy": dict_epi,
        "mycenaean_orthography": ortho,
    }

    if run_full:
        e_basic_c2r = enumerate_all_quartets(all_quads_c2r, seq_to_groups_c2r, basic_idx, basic_forms, expanded_forms, exp_idx)
        e_basic_r2c = enumerate_all_quartets(all_quads_r2c, seq_to_groups_r2c, basic_idx, basic_forms, expanded_forms, exp_idx)
        e_lb_c2r = enumerate_all_quartets(all_quads_c2r, seq_to_groups_c2r, lb_idx, basic_forms, expanded_forms)
        e_lb_r2c = enumerate_all_quartets(all_quads_r2c, seq_to_groups_r2c, lb_idx, basic_forms, expanded_forms)
        e_exp_c2r = enumerate_all_quartets(all_quads_c2r, seq_to_groups_c2r, exp_idx, basic_forms, expanded_forms)
        e_exp_r2c = enumerate_all_quartets(all_quads_r2c, seq_to_groups_r2c, exp_idx, basic_forms, expanded_forms)
        report["full_enumeration"] = {
            "basic_c2r": {k: v for k, v in e_basic_c2r.items() if k != "uniques"},
            "basic_r2c": {k: v for k, v in e_basic_r2c.items() if k != "uniques"},
            "lb_c2r": {k: v for k, v in e_lb_c2r.items() if k != "uniques"},
            "lb_r2c": {k: v for k, v in e_lb_r2c.items() if k != "uniques"},
            "expanded_c2r": {k: v for k, v in e_exp_c2r.items() if k != "uniques"},
            "expanded_r2c": {k: v for k, v in e_exp_r2c.items() if k != "uniques"},
        }
        report["all_unique_basic_c2r"] = e_basic_c2r["uniques"]
        report["all_unique_basic_r2c"] = e_basic_r2c["uniques"]

    if args.out:
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Readable CLI summary
    print(f"Eligible connected <=9-stamp quartets (direction-invariant): {len(all_quads_c2r):,}")
    print("\n1. Direct zero-free-parameter predictions from the 9 Poseidon core values:")
    for d in poseidon_dp:
        print(f"   {','.join(d['groups']):<4}  {d['reading']:<12}  basic={d['in_basic']}  expanded={d['in_expanded']}")

    print(f"\n2. Matched A1 + B8 (9 stamps): {len(a1_b8['unique_in_basic'])} of {a1_b8['total_eligible']} unique in basic.tsv:")
    for row in a1_b8["unique_in_basic"]:
        other = "+".join(row["other_two"])
        print(f"   {other:<9}  basic={row['basic_solutions']}  lb={row['lb_solutions']}  expanded={row['expanded_solutions']}  A1={row['readings']['A1']}  B8={row['readings']['B8']}")

    if run_full:
        print("\n3. Full exact 5,264-quartet enumeration:")
        for key, stats in report["full_enumeration"].items():
            extra = f", stays_unique_exp={stats['stays_unique_in_expanded']}" if stats["stays_unique_in_expanded"] is not None else ""
            print(
                f"   {key:<13}  unique={stats['unique_count']:2d} ({stats['unique_pct_of_all']:.2f}%), "
                f"direct_basic_hit={stats['uniques_with_ge1_direct_basic_hit']:2d}/"
                f"{stats['uniques_with_ge1_direct_prediction']:2d} predicting{extra}"
            )
    else:
        print("\n3. Full exact 5,264-quartet enumeration: skipped (--quick; pass --full to run)")

    lb_tot = ortho["lb_basic_total"]
    print(f"\n4. Linear B spelling comparison on §5 readings (against {lb_tot:,} Linear B-inclusive forms in basic.tsv):")
    for bg, info in ortho["bigram_checks"].items():
        print(f"   {bg:<8}  LB basic={info['lb_basic_count']:2d}/{lb_tot}   Disc={len(info['disc_groups'])} ({', '.join(info['disc_groups'])})")
    suijo = ortho["suffix_checks"]["-SU-I-JO"]
    print(f"   -SU-I-JO  LB basic={suijo['lb_basic_count']:2d}/{lb_tot}   Disc={suijo['disc_count']} ({', '.join(suijo['disc_groups'])})")
    ijo = ortho["suffix_checks"]["-I-JO"]
    print(f"   -I-JO     LB basic={ijo['lb_basic_count']}/{lb_tot} ({ijo['lb_basic_pct']:.2f}%)   Disc={ijo['disc_count']}/61 ({ijo['disc_pct']:.2f}%)")
    print(f"   Doublet impressions on Disc:       {ortho['greek_specific_doublet_impressions']}")
    print(f"   Priest glide variants in LB basic: {ortho['priest_glide_variants']}")
    print(f"   Poseidon variants in LB basic:     {ortho['poseidon_stem_variants']}")

    b11 = dict_epi["b11_progression_with_core"]
    dstat = dict_epi["dictionary"]
    pstat = dict_epi["published_61_breakdown"]
    print("\n5. Lexicon & ablation check:")
    print(f"   B11 progression (core enforced): {b11['core_only']} -> {b11['core_plus_ra']} -> {b11['core_plus_ra_ro']}")
    print(f"   basic.tsv: {dstat['basic_total']} ({dstat['basic_lb_only']} LB-only, {dstat['basic_la_only']} LA-only, {dstat['basic_shared']} shared; {dstat['basic_hapax']} hapax = {dstat['basic_hapax_pct']:.2f}%)")
    print(f"   §5 breakdown: {pstat['matched_basic_groups']} basic ({pstat['matched_basic_distinct']} distinct), {pstat['matched_expanded_only_groups']} exp-only, {pstat['complete_unmatched_groups']} complete unmatched, {pstat['partially_unassigned_groups']} partial, {pstat['damaged_groups']} damaged")
    print(f"   Ablation combined >= 2 ({dstat['non_hapax_combined']} forms): core solutions = {pstat['poseidon_core_solutions_in_non_hapax_combined']}")
    print(f"   Ablation linear_b >= 2 ({dstat['non_hapax_lb']} forms): {len(pstat['surviving_non_hapax_lb_groups'])} groups survive; core solutions = {pstat['poseidon_core_solutions_in_non_hapax_lb']}")


if __name__ == "__main__":
    main()
