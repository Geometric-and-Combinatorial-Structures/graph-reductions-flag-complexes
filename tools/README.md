# Calculation and verification tools

The main interfaces are [`generate.py`](../generate.py), which exports named graphs, and [`reproduce.py`](../reproduce.py), which checks the finite examples and table records. The [reproduction guide](../docs/reproduction.md) introduces their mathematical inputs and outputs. The tools below support particular parts of those calculations.

| Tools | Purpose |
|---|---|
| `check_cardinalities.py`, `generate_cardinalities.py` | Compare the reference table with the numerical records and format its two LaTeX panels |
| `check_secondary_results.py`, `build_supplement_tables.py` | Check the auxiliary catalogs and format their tables |
| `check_census_row.py` | Compare a newly completed census, its graph universe and homology decisions with a Table 2 row |
| `reproduce_closures.py`, `check_closure_saturation.py` | Generate the union of closures and verify it by testing every missing edge |
| `check_supplement.py` | Reconstruct the disc attachment degrees and compare the three individual closures and their first entries |
| `generate_local_K4_catalogue.py`, `check_local_K4_catalogue.py` | Generate and check the 643-graph set used in the cut-vertex reduction |
| [`figures/`](figures/) | Generate the witness drawings and check their edges, homology and reductions |
| [`homology/`](homology/) | Classify the unresolved graphs from a complete enumeration by integer and field homology |
| `integrity.py`, `check_repository.py` | Check the input inventory, local documentation links and the reference closure calculation |

`clique_homology.py`, `strong_contractible.py`, `kdismantlable.py`, `dunce_hat.py` and `ripser_z3_check.py` are earlier project utilities with separate interfaces and optional scientific-Python dependencies. The checks used by the main reproduction command are listed in the [verification map](../docs/verification-scope.md).
