# Reference figures and tables

The files under [`article/`](article/) are the TikZ panels and LaTeX tables in *Graph reductions and the topology of flag complexes*. The three [supplementary tables](supplement/tables/) belong to *Finite closures and graph certificates*. These fragments preserve the vertex labels and numerical formatting used in both works.

The [figure generators](../tools/figures/README.md) reconstruct the three panels and four witness tables. The [cardinality table generator](../tools/generate_cardinalities.py) reads the twelve counts per order from the mathematical CSV. The [supplementary table generator](../tools/build_supplement_tables.py) reads the graph catalogues and the reduction certificate. Each generator accepts `--check` to compare its output with the corresponding files.
