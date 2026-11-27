#!/usr/bin/env python3
"""Check all admissible one-edge extensions of the 2,271 order-14 representatives.

Requires nauty labelg. Run the finite verifier as well to check paths from the
initial graphs, strong nonmembership and integral homology of the representatives.
"""

import argparse
import csv
import json
import subprocess
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "finite" / "data"
sys.dont_write_bytecode = True
sys.path.insert(0, str(DATA))
from check_small_closures import decode, edge, encode, induced, strong


def canonical(codes, labelg):
    codes = list(codes)
    run = subprocess.run([labelg, "-qg"], input="\n".join(codes) + "\n",
                         encoding="ascii", capture_output=True, check=True)
    canonical_codes = run.stdout.splitlines()
    if len(canonical_codes) != len(codes):
        raise ValueError("labelg did not return one canonical graph6 encoding per input.")
    return canonical_codes


def verify(labelg):
    with (DATA / "acyclic_not_strong_14_closure.tsv").open(encoding="ascii", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    catalogue = set(canonical((row["graph6"] for row in rows), labelg))
    if len(rows) != 2271 or len(catalogue) != len(rows):
        raise ValueError("Expected 2,271 distinct isomorphism classes in the catalogue.")

    missing = 0
    extensions = []
    for row in rows:
        graph = decode(row["graph6"])
        if len(graph) != 14:
            raise ValueError("A catalogue representative has order other than 14.")
        for u, v in combinations(range(len(graph)), 2):
            if graph[u] & (1 << v):
                continue
            missing += 1
            if strong(induced(graph, graph[u] & graph[v])):
                extensions.append(encode(edge(graph, u, v, True)))

    frequencies = Counter(canonical(extensions, labelg))
    outside = frequencies.keys() - catalogue
    for code in sorted(outside):
        if not strong(decode(code)):
            raise ValueError(f"An admissible extension lies outside both the catalogue and I_S: {code}")

    closures = json.loads((DATA / "small_closure_certificates.json").read_text())["closures"]
    boundary = {state["graph6"] for closure in closures.values()
                for state in closure["states"] if state["strong"]}
    if outside != set(canonical(boundary, labelg)):
        raise ValueError("The exterior successors differ from the three first-entry sets.")
    seeds = (ROOT / "data" / "stuck_14_K4free.g6").read_text(encoding="ascii").splitlines()
    seed_classes = set(canonical(seeds, labelg))
    if len(seeds) != 51 or len(seed_classes) != 51 or catalogue - frequencies.keys() != seed_classes:
        raise ValueError("The catalogue classes with no predecessor differ from the 51 initial graphs.")

    inside = frequencies.keys() & catalogue
    counts = {"missing_edges": missing, "admissible_additions": len(extensions),
              "additions_inside": sum(frequencies[g] for g in inside), "classes_inside": len(inside),
              "additions_outside": sum(frequencies[g] for g in outside), "classes_outside": len(outside)}
    expected = {"missing_edges": 102135, "admissible_additions": 9034,
                "additions_inside": 8976, "classes_inside": 2220, "additions_outside": 58, "classes_outside": 52}
    if counts != expected:
        raise ValueError(f"One-edge extension counts differ from the supplementary results: {counts}")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labelg", default="labelg", help="nauty labelg executable (default: labelg on PATH)")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.labelg), indent=2))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Verification failed: {error}\n")
