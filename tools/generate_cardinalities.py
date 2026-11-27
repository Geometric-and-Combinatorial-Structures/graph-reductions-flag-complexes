#!/usr/bin/env python3
"""Render the two mathematical table panels from the selected CSV.

This formats retained and mathematically adjudicated results; it does not
repeat the census. Run from any working directory. Inputs are explicit and
the output can be placed in a disposable build directory for comparison.
"""
from pathlib import Path
import argparse
import csv


def render(csv_path):
    fields = ["connected", "chi1", "acyclic_F2", "acyclic_Z", "I", "I_S",
              "I_SV", "3_Dis", "2_Dis", "1_Dis", "0_Dis", "cones"]
    with csv_path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if [int(row["n"]) for row in rows] != list(range(3, 15)):
        raise ValueError("Expected each order 3 through 14 exactly once, in order")
    for row in rows:
        expected_universe = "connected_K4_free" if int(row["n"]) == 14 else "connected"
        if row["universe"] != expected_universe:
            raise ValueError(f"Unexpected universe at order {row['n']}")
        for field in fields:
            if int(row[field]) < 0:
                raise ValueError("Cardinalities must be nonnegative integers")
    # The combined headings in Table 2 assert equal counts within each row.
    for row in rows:
        if row["acyclic_Z"] != row["I"] or not row["2_Dis"] == row["3_Dis"] == row["I_SV"]:
            raise ValueError(f"Combined Table 2 columns differ at order {row['n']}")

    def body(columns):
        lines = []
        for row in rows:
            n = int(row["n"])
            label = str(n)
            if n == 14:
                lines.append(r"\addlinespace[2pt]\cmidrule(lr){1-" + str(len(columns) + 1) + "}")
                label += r"$^{\dagger}$"
            cells = [r"\num{" + row[field] + "}" for field in columns]
            lines.append(" & ".join([label, *cells]) + r" \\")
        return "\n".join(lines) + "\n"

    top = r"""\begingroup
\footnotesize
\setlength{\tabcolsep}{1pt}
\renewcommand{\arraystretch}{1.07}
\sisetup{group-separator={,}}
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}rrrrr@{}}
\toprule
\multicolumn{5}{c}{All connected graphs for $3\le n\le13$ and connected $K_4$-free graphs for $n=14$ ($\dagger$)} \\
\midrule
$n$ & Connected & $\chi=1$ & $\mathcal A_{\mathbb F_2}$ & $\mathcal A_{\ZZ}=\I$ \\
\midrule
"""
    second = r"""\bottomrule
\end{tabular*}
\par\smallskip
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}rrrrrr@{}}
\toprule
$n$ & $\IS$ & $2\text{-Dis}=3\text{-Dis}=\ISV$ & $1$-Dis & $0$-Dis & Cones \\
\cmidrule(r){1-1}\cmidrule(lr){2-2}\cmidrule(lr){3-3}\cmidrule(lr){4-4}\cmidrule(lr){5-5}\cmidrule(l){6-6}
"""
    end = r"""\bottomrule
\end{tabular*}
\endgroup
"""
    return (top + body(["connected", "chi1", "acyclic_F2", "acyclic_Z"]) +
            second + body(["I_S", "2_Dis", "1_Dis", "0_Dis", "cones"]) + end)


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path,
                        default=root / "data/cardinalities.csv")
    parser.add_argument("--output", type=Path,
                        default=root / "reference/article/tables/cardinalities.tex")
    parser.add_argument("--check", action="store_true",
                        help="Compare with the existing output without writing")
    args = parser.parse_args()
    content = render(args.csv)
    if args.check:
        if args.output.read_text(encoding="utf-8") != content:
            raise SystemExit("Table differs from CSV rendering")
        print("PASS: table exactly matches CSV rendering")
    else:
        args.output.write_text(content, encoding="utf-8")
        print(args.output)


if __name__ == "__main__":
    main()
