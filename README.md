# Graph reductions and the topology of flag complexes

Code, data and certificates for the article *Graph reductions and the topology of flag complexes*, by Jesús F. Espinoza, Martín Eduardo Frías-Armenta, Rosalía G. Hernández-Amador and Héctor A. Hernández-Hernández, and its supplement *Finite closures and graph certificates*.

A graph determines a flag complex by taking its cliques as simplices. The article studies when this complex is contractible and when the graph can be reduced to a single vertex by admissible deletions. Here an admissible vertex or edge deletion requires its open or common neighbourhood, respectively, to belong to the recursively defined family $\mathfrak I_S$ of strong I-contractible graphs. The smallest examples separating these properties have 14 vertices. A related example of order 13 separates acyclicity over $\mathbb F_2$ from integral acyclicity. Its first integral homology is $\mathbb Z/3$.

## Reproduce the finite calculations

From the repository root, run the following command on a POSIX system with Python 3.11 or later.

```bash
python3 reproduce.py
```

The command uses the Python standard library. It reconstructs the labelled examples and their reduction certificates, computes integral homology, checks the finite catalogues and compares the entries of Table 2 with their enumeration records. Each run writes a new directory under `results/` and returns a nonzero exit status if a required check fails. To inspect a single example, `python3 generate.py --graph G14a --format json` exports the graph with the vertex labels used in the article. [Finite reproduction](docs/reproduction.md) · [Examples and vertex labels](docs/examples.md)

## Locate a result

| Mathematical question | Data and calculation |
|---|---|
| Which deletions and additions certify the examples of orders 13, 14 and 15? | [Disc presentations, neighbourhoods and reduction sequences](finite/certificates/README.md) |
| How many connected graphs belong to each family? | [Table 2 in CSV](data/cardinalities.csv), [full enumeration](docs/full-reproduction.md) and [two cop-win counts at order 10](verification/cop-win-10/) |
| Which eight $K_4$-free graphs of order 14 are I-contractible and lie outside $\mathfrak I_S$? | [Representatives, addition paths and certifying edges](finite/data/K4_free_I_not_strong_14.tsv) |
| Which graphs can be reached from the 51 initial graphs by admissible edge additions? | [Catalogue and meanings of its columns](finite/data/README.md) and [regeneration and saturation checks](verification/closures51/README.md) |
| How are the surfaces, boundary words and homology groups determined? | [Finite closures and unfoldings](docs/secondary-results.md) |
| Which graphs first separate 1- and 2-dismantlability? | [Twenty representatives of order 12 and their invariants](finite/data/strictly_2dis_12.tsv) |

Table 2 counts isomorphism classes of connected graphs. Orders 3 through 13 include all connected graphs, while order 14 includes all connected $K_4$-free graphs. Generating those universes from scratch requires nauty and a C11 compiler. The homology stage for orders 13 and 14 also requires NumPy and Ripser. These enumerations are substantially larger than the finite certificate checks. The result-by-result guide identifies the role of each calculation. [Verification map](docs/verification-scope.md) · [Definitions](docs/results.md) · [Regenerating the figures](tools/figures/README.md)

## Citation and licences

[CITATION.cff](CITATION.cff) gives the citation for this software and data release. The version-specific identifier for release 1.0.0 is [DOI 10.5281/zenodo.24584682](https://doi.org/10.5281/zenodo.24584682). The authors' source code is licensed under the [MIT License](LICENSE), and their data, mathematical exposition and figures under [CC BY 4.0](LICENSE-DATA). Attributions for previously published examples appear in the [bibliography](docs/bibliography.md).
