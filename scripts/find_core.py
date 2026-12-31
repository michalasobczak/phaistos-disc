#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Find every one-to-one reading of A1, B8, A6 and B24 in the article dictionaries."""

import argparse
import csv
from pathlib import Path
import re


DATA = Path(__file__).resolve().parents[1] / "data"

# The numbers identify stamps. The transcription starts at the rim.
# The order of these four entries defines the successive tests in the article.
RIM_TO_CENTER = {
    "A1": ("02", "12", "13", "01", "18"),
    "B8": ("15", "07", "13", "01", "18"),
    "A6": ("27", "45", "07", "12"),
    "B24": ("07", "45", "07"),
}


def read_forms(path):
    """Read only the normalized spellings. Frequencies and meanings play no role."""
    forms = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        if not rows.fieldnames or "form" not in rows.fieldnames:
            raise ValueError(f"{path} needs a tab-separated 'form' column")
        for row in rows:
            form = row["form"] or ""
            if not re.fullmatch(r"[A-Z]+[0-9]?(?:-[A-Z]+[0-9]?)+", form):
                raise ValueError(f"{path}, line {rows.line_num}: invalid form {form!r}")
            forms.add(form)
    if not forms:
        raise ValueError(f"{path} has no spellings")
    return forms


def pattern(sequence):
    """Return the index of the first occurrence of each item, e.g. (0, 1, 0)."""
    return tuple(sequence.index(item) for item in sequence)


def index_words(forms):
    """Keep distinct spellings in alphabetical order within each pattern."""
    words = {}
    for form in sorted(set(forms)):
        labels = form.split("-")
        words.setdefault(pattern(labels), []).append(labels)
    return words


def compatible(candidate, key, used):
    """A known stamp must keep its label. A new stamp must use a free label."""
    for stamp, label in candidate.items():
        if stamp in key:
            if key[stamp] != label:
                return False
        elif label in used:
            return False
    return True


def solve(groups, words, trace=None):
    """Start with an empty key. Return all solutions and the number of visits."""
    # Equal patterns enforce both directions of the mapping inside a group.
    options = {
        name: [dict(zip(stamps, labels)) for labels in words.get(pattern(stamps), ())]
        for name, stamps in groups.items()
    }
    solutions = []
    visits = 0

    def visit(remaining, key, last="start"):
        nonlocal visits
        visits += 1
        if not remaining:
            solutions.append(key)
            if trace:
                trace(f"{visits:3}  {last:<24} solution")
            return

        # Pick the shortest list. Ties follow the order of the input groups.
        name = min(remaining, key=lambda group: len(remaining[group]))
        if trace:
            sizes = " ".join(f"{g}={len(rows)}" for g, rows in remaining.items())
            action = f"try {name}" if remaining[name] else "backtrack"
            trace(f"{visits:3}  {last:<24} {sizes}  -> {action}")

        for assignment in remaining[name]:
            # Every candidate already agrees with the key on the path to this node.
            extended = {**key, **assignment}
            used = set(extended.values())

            rest = {
                group: [word for word in rows if compatible(word, extended, used)]
                for group, rows in remaining.items() if group != name
            }
            step = ""
            if trace:
                step = name + " " + "-".join(extended[s] for s in groups[name])
            visit(rest, extended, step)

    visit(options, {})
    return solutions, visits


def report(title, forms, groups, trace):
    print(f"\n{title} dictionary ({len(forms):,} forms)")
    words = index_words(forms)
    prefix = {}
    counts = []
    for name in groups:
        prefix[name] = groups[name]
        final = len(prefix) == len(groups)
        solutions, visits = solve(prefix, words, print if final and trace else None)
        counts.append((" + ".join(prefix), len(solutions)))
    print(f"  {'Groups':<22} {'Combinations':>12}")
    for label, count in counts:
        print(f"  {label:<22} {count:>12,}")
    print(f"  Four-group search completed in {visits} visits.")
    if not solutions:
        print("  No matching key.")
    for number, key in enumerate(solutions, 1):
        print(f"  Solution {number} of {len(solutions)}")
        for name, stamps in groups.items():
            reading = "-".join(key[s] for s in stamps)
            print(f"    {name:<3}  {'-'.join(stamps):<14}  {reading}")
        print(f"  Key ({len(key)} stamps): " + "  ".join(f"{s}={key[s]}" for s in sorted(key)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dictionary", choices=("basic", "expanded", "both"), default="both",
                        help="run one search or both (default)")
    parser.add_argument("--from-rim", action="store_true", help="read from the rim toward the center")
    parser.add_argument("--trace", action="store_true", help="print every four-group search step")
    parser.add_argument("--data-dir", type=Path, default=DATA, help="directory with the dictionary TSV files")
    args = parser.parse_args()
    groups = {g: stamps if args.from_rim else stamps[::-1] for g, stamps in RIM_TO_CENTER.items()}
    try:
        basic = read_forms(args.data_dir / "basic.tsv")
        if args.dictionary != "basic":
            expanded = basic | read_forms(args.data_dir / "additional.tsv")
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    print("Rim to center" if args.from_rim else "Center to rim")
    if args.dictionary != "expanded":
        report("Basic", basic, groups, args.trace)
    if args.dictionary != "basic":
        report("Expanded", expanded, groups, args.trace)


if __name__ == "__main__":
    main()
