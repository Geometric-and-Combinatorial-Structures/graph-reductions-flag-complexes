# Admissible edge additions from the 51 initial graphs

The supplement follows admissible edge additions from 51 specified $K_4$-free graphs of order 14. Its catalogue contains the isomorphism classes reached outside $\mathfrak I_S$. Two calculations check that this catalogue is exhaustive for the specified starting graphs. Both use nauty's `labelg` to compare graphs up to isomorphism. Run the commands from the repository root and give the path to your installation of `labelg`.

## Regeneration from the initial graphs

```bash
python3 tools/reproduce_closures.py --cc gcc --labelg /path/to/labelg --output results/closures51
```

This command compiles the C11 classifier. It explores all admissible edge additions from the initial graphs until an extension first belongs to $\mathfrak I_S$. Canonical labelling identifies the 8,084 output records outside $\mathfrak I_S$ with 2,271 distinct classes. The command compares the complete set with the deposited catalogue. The new output directory contains the graph lists, logs and report. A [reference run](run.json) records the input and output hashes.

## Saturation of the deposited catalogue

```bash
python3 tools/check_closure_saturation.py --labelg /path/to/labelg
```

Here the starting point is the entire deposited catalogue. A separate Python recurrence tests all 102,135 missing edges of its representatives. Of the 9,034 admissible additions, 8,976 lead back to the catalogue. The other 58 yield 52 distinct classes, each admitting a reduction to $K_1$. The only representatives without a predecessor in the catalogue are the 51 initial classes. Combined with the paths and the exclusion of every listed class from $\mathfrak I_S$, these tests establish equality with the specified union of closures.

The standard-library command `python3 reproduce.py` replays each path and checks the exclusions, homology and pairwise non-isomorphism. It also reconstructs the individual closures of the three I-contractible initial graphs. The [verification map](../../docs/verification-scope.md) identifies the separate enumeration that supplies the 51 starting classes.
