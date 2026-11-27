#!/usr/bin/env python3
"""Verify disc attaching degrees, closure overlaps and eight labelled reductions."""

import csv
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "finite" / "data"
sys.dont_write_bytecode = True
sys.path.insert(0, str(DATA))
from check_small_closures import SEEDS, decode, edge, induced, invariant, isomorphic, strong
from check_unfoldings import UF, reconstruct


def check(condition, message):
    if not condition:
        raise ValueError(message)


def disc_degree(component):
    """Contract a spanning tree of the boundary image and count signed traversals."""
    links = component["vertex_links"]
    fibres = Counter(vertex["image_vertex"] for vertex in links)
    for vertex in links:
        if not vertex["boundary"]:
            check(fibres[vertex["image_vertex"]] == 1, "An interior vertex has a nontrivial fibre.")

    # All open edges with two incident triangles were glued before the quotient.
    # The unglued sides are the boundary. Only vertices still require a fibre test.
    word, = component["boundary_words"]
    steps = list(zip(word, word[1:] + word[:1]))
    edges = {tuple(sorted(pair)) for pair in steps}
    check(all(a != b for a, b in edges), "The boundary image has a loop.")
    forest = UF()
    chords = []
    for a, b in sorted(edges):
        if forest.find(a) == forest.find(b):
            chords.append((a, b))
        else:
            forest.join(a, b)
    check(len({forest.find(v) for v in word}) == 1 and len(chords) == 1,
          "The boundary image is not connected and unicyclic.")
    start, end = chords[0]
    return abs(steps.count((start, end)) - steps.count((end, start)))


def verify_unfoldings():
    with (DATA / "stuck_14_K4free.tsv").open(encoding="ascii", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    check(len(rows) == len({row["graph6"] for row in rows}) == 51, "Expected 51 distinct encodings.")
    by_degree = defaultdict(set)
    surfaces = Counter()
    for row in rows:
        code = row["graph6"]
        graph = decode(code)
        for u, neighbours in enumerate(graph):
            check(neighbours != 0, f"Isolated vertex {u} in {code}")
            for v in range(u + 1, len(graph)):
                if neighbours & (1 << v):
                    check(neighbours & graph[v], f"Edge {(u, v)} belongs to no triangle in {code}")
        components = reconstruct(code)
        types = tuple(sorted(component["type"] for component in components))
        surfaces[types] += 1
        if types == ("disc",):
            degree = disc_degree(components[0])
            check((degree, row["H1_Z"]) in {(1, "trivial"), (3, "Z/3")},
                  f"Boundary degree and integral first homology disagree for {code}")
            by_degree[degree].add(code)

    check(surfaces == {("disc",): 48, ("annulus",): 2, ("annulus", "disc"): 1},
          "The surface distribution differs from the catalogue.")
    check(by_degree[1] == set(SEEDS.values()) and len(by_degree[3]) == 45,
          "Unexpected distribution of disc degrees.")
    return {degree: len(graphs) for degree, graphs in sorted(by_degree.items())}


def verify_overlaps():
    closures = json.loads((DATA / "small_closure_certificates.json").read_text())["closures"]
    seeds = ("G14a", "G14b", "G14c")
    # Class identifiers are shared across seeds. The degree multiset only filters
    # candidates; a graph enters an existing class only after exact isomorphism.
    representatives = defaultdict(list)
    families = {False: [], True: []}
    for seed in seeds:
        groups = {False: set(), True: set()}
        for state in closures[seed]["states"]:
            code = state["graph6"]
            graph = decode(code)
            bucket = representatives[invariant(graph)]
            representative = next((name for name, prior in bucket if isomorphic(graph, prior)), None)
            if representative is None:
                representative = code
                bucket.append((code, graph))
            group = groups[state["strong"]]
            check(representative not in group, f"Repeated isomorphism class in {seed}.")
            group.add(representative)
        for strong in groups:
            families[strong].append(groups[strong])
    report = {}
    for strong, name, sizes, overlaps in (
        (False, "outside", [16, 10, 5], [0, 2, 0]),
        (True, "first_entry", [32, 16, 8], [0, 4, 0]),
    ):
        groups = families[strong]
        measured_sizes = list(map(len, groups))
        measured_overlaps = [len(a & b) for a, b in combinations(groups, 2)]
        check(measured_sizes == sizes and measured_overlaps == overlaps,
              f"Unexpected class counts or pairwise intersections for {name}.")
        report[name] = {"sizes_abc": sizes, "intersections_ab_ac_bc": overlaps,
                        "union": len(set.union(*groups))}
    check(set.union(*families[False]).isdisjoint(set.union(*families[True])),
          "A graph occurs both outside the class and on its first-entry boundary.")
    return report


def verify_seed_edges():
    """Identify all K4-free admissible additions in the proof of Theorem 5.2."""
    expected = {"G14a": {(3, 8): 12, (4, 6): 11},
                "G14b": {(0, 6): 12, (1, 6): 11}, "G14c": {}}
    for name, code in SEEDS.items():
        graph = decode(code)
        candidates = {}
        for u, v in combinations(range(len(graph)), 2):
            if graph[u] & (1 << v):
                continue
            common = graph[u] & graph[v]
            check(common, f"A nonedge of {name} has no common neighbour.")
            if common.bit_count() == 1:
                candidates[u, v] = common.bit_length() - 1
        check(candidates == expected[name], f"The K4-free admissible additions differ for {name}.")
        if len(candidates) == 2:
            (u, v), (x, y) = candidates
            first = edge(graph, u, v, True)
            second = edge(graph, x, y, True)
            check((first[x] & first[y]) == (graph[x] & graph[y])
                  and (second[u] & second[v]) == (graph[u] & graph[v]),
                  f"The two candidate additions interact in {name}.")
    graph_a = decode(SEEDS["G14a"])
    check((graph_a[12].bit_count(), graph_a[11].bit_count()) == (8, 7),
          "The two single-edge extensions of G14a have incorrect distinguishing degrees.")
    graph_b = decode(SEEDS["G14b"])
    permutation = [1, 0, 2, 4, 3, 5, 6, 8, 7, 9, 10, 12, 11, 13]
    check(sorted(permutation) == list(range(len(graph_b))), "Invalid G14b permutation.")
    for u, v in combinations(range(len(graph_b)), 2):
        check(bool(graph_b[u] & (1 << v)) ==
              bool(graph_b[permutation[u]] & (1 << permutation[v])),
              "The stated permutation does not preserve the edges of G14b.")
    check({permutation[0], permutation[6]} == {1, 6},
          "The automorphism does not exchange the two candidate edges.")
    return {"K4_free_additions_abc": [len(expected[name]) for name in SEEDS],
            "G14a_distinguishing_degrees": [8, 7], "G14b_automorphism": permutation}


def verify_eight_reductions():
    """Replay the certificates in the original graph6 vertex labels."""
    records = json.loads((ROOT / "data/eight-extension-reductions.json").read_text())
    with (DATA / "K4_free_I_not_strong_14.tsv").open(encoding="ascii", newline="") as stream:
        expected = {row["graph6"]: json.loads(row["certifying_edge"])
                    for row in csv.DictReader(stream, delimiter="\t")}
    check(len(records) == len(expected) == 8 and {r["graph6"] for r in records} == expected.keys(),
          "The reduction certificates do not cover the eight catalogue graphs.")

    lengths = []
    for record in records:
        code = record["graph6"]
        graph = decode(code)
        u, v = record["added_edge"]
        check(record["added_edge"] == expected[code] and u != v and not graph[u] & (1 << v),
              f"The added edge does not match the catalogue for {code}.")
        check(not strong(graph) and strong(induced(graph, graph[u] & graph[v])),
              f"The original graph or the added edge has the wrong status for {code}.")
        graph = edge(graph, u, v, True)
        active = (1 << len(graph)) - 1
        for step in record["deletions"]:
            check(len(step) in (1, 2) and len(set(step)) == len(step)
                  and all(0 <= x < len(graph) and active & (1 << x) for x in step),
                  f"Invalid deletion in the certificate for {code}: {step}")
            u = step[0]
            neighbours = graph[u] & active
            if len(step) == 1:
                active ^= 1 << u
            else:
                v = step[1]
                check(neighbours & (1 << v), f"Absent edge in {code}: {step}")
                neighbours &= graph[v]
                graph = edge(graph, u, v, False)
            check(strong(induced(graph, neighbours)), f"Inadmissible deletion in {code}: {step}")
        check(active == 1 << record["last_vertex"], f"Incorrect last vertex for {code}.")
        lengths.append(len(record["deletions"]))
    return lengths


if __name__ == "__main__":
    print(json.dumps({"closure_classes": verify_overlaps(),
                      "eight_extension_reduction_lengths": verify_eight_reductions(),
                      "three_seed_edge_tests": verify_seed_edges(),
                      "discs_by_absolute_attaching_degree": verify_unfoldings()}, indent=2))
