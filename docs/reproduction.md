# Reproducing the finite calculations

With Python 3.11 or later on a POSIX system, open a terminal in the repository root and run

```bash
python3 reproduce.py
```

The default command uses the standard library. Run Python with assertions enabled. A successful run prints `PASS` and the location of the reports under `results/`. To choose your own new output directory, add `--output results/my-check`. Each stage records its commands, exit status, elapsed time, output and errors. A failed stage, including an expired time limit, makes the command exit with a nonzero status.

## What the default run computes

The five named graphs have explicit disc presentations. The verifier reconstructs the gluings, computes first integral homology from the oriented triangle boundaries, checks each neighbourhood used to obstruct a deletion, and replays the reductions of the one-edge extensions. From the 51 order-14 graphs, it reconstructs the unfoldings and their components, checks the interior fibres in the 48 disc cases, and calculates the degrees of the boundary identifications.

For the three I-contractible initial graphs the verifier reconstructs all admissible edge additions up to the first entry into $\mathfrak I_S$. For all 2,271 members of the full catalogue it checks an admissible path, exclusion from $\mathfrak I_S$, first homology and pairwise non-isomorphism. The independent saturation test and full regeneration of this catalogue require nauty. [Commands for the two calculations](../verification/closures51/README.md)

For the cardinality table, the program compares all 144 counts with their recorded sources and tests the exceptional graphs. It also checks the 20 strictly 2-dismantlable representatives, the finite $K_4$-free cut-vertex test and the four attributed examples of Adamaszek. The [verification map](verification-scope.md) identifies the mathematical role of each check and the [full census guide](full-reproduction.md) describes how to generate the graph universes again.

## Testing the classifier

```bash
python3 reproduce.py --extended --cc gcc --output results/extended
```

This route requires a C11 compiler. It includes the default calculations and compares the C classifier with direct recursions on all 1,100 labelled graphs of orders 0–5 and their 33,867 induced states. The comparison includes disconnected graphs, empty neighbourhoods and every possible first deletion. [Implementation and test domain](../verification/current_recurrences/README.md)

## Inspecting a graph or an illustration

```bash
python3 generate.py --graph G14a --extension --format json
python3 tools/copy_notebook.py
```

The first command prints a labelled one-edge extension. The second creates a working copy of the [notebook](../notebooks/reproduce.ipynb) under `results/notebook/`. Its cells calculate the first homology of $G_{13}$, compare $G_{14}^a$ with its extension and read the coefficient columns of Table 2. Open the copy in Jupyter or run the cells with `python3 tests/run_notebook.py`. To reconstruct the drawings, use the [TikZ generators and witness checks](../tools/figures/README.md).

## Reports and input identity

`report.txt` summarises the required stages. `report.json` gives their commands, elapsed times, statuses and the input inventories. The `--timeout SECONDS` option sets a positive time limit of at most 100,000 seconds for each stage. The finite driver runs eleven bounded subprocesses and receives time for all eleven. The archived numerical inputs and reference tables are covered by SHA-256 manifests. [Maintaining the inputs](../CONTRIBUTING.md)
