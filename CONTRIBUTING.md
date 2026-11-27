# Maintaining the calculations

When changing an enumeration or certificate, identify the mathematical statement and graph universe it supports. Preserve the vertex labels shared by the graph encodings, certificates, figures and reference tables. For a new enumeration retain the generator and classifier identities, residue coverage, counters and lists of exceptional graphs. Every graph left undecided by a bounded search requires either a positive certificate or an obstruction.

The C classifier and original numerical catalogues derive from the project source snapshot `c2b246a7626c59ea521f2d898b06bc256453d6e8`. The [enumeration records](finite/provenance/README.md) identify the original runs and the checks performed on their outputs. The deposited table and figure fragments in [`reference/`](reference/) give the numerical and graphical objects against which the generators are tested.

## Input inventories

Changes in `finite/data/`, `finite/certificates/`, `finite/provenance/` and the TSV files in `finite/figures/` require updating the byte counts and SHA-256 values in `finite/integrity_manifest.json` and its companion digest. After inspecting the intended changes and checking the affected generators, update the repository inventory and run the checks.

```bash
python3 tools/integrity.py --write
python3 reproduce.py --extended --cc gcc
```

Generated outputs belong under `results/` or `build/`. The notebook working copy belongs in `results/notebook/`; the distributed notebook participates in the input inventory. [Classifier and driver regressions](v2/README.md#regression-suite) · [Full enumeration procedure](docs/full-reproduction.md)
