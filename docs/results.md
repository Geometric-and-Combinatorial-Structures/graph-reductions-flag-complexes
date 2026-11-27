# Graph families and counting conventions

Throughout, $G$ is a finite simple graph. Its clique complex $\operatorname{cl}(G)$ has one simplex for each clique of $G$. Write $\mathcal A_R$ for the family of graphs whose clique complexes have vanishing reduced homology with coefficients in $R$. The two coefficient groups in Table 2 are $\mathbb Z$ and $\mathbb F_2$.

## Admissible reductions

Write $N_G(v)$ for the graph induced by the neighbours of $v$ and $N_G(u,v)$ for the graph induced by the common neighbours of $u$ and $v$. The family $\mathfrak I_S$ contains $K_1$ and excludes the empty graph. A graph of order at least two belongs to $\mathfrak I_S$ if it admits one of the following choices.

- A vertex $v$ with both $N_G(v)$ and $G-v$ in $\mathfrak I_S$.
- An edge $uv$ with both $N_G(u,v)$ and $G-uv$ in $\mathfrak I_S$.

A deletion is admissible if the corresponding neighbourhood belongs to $\mathfrak I_S$. The recursion tests whether admissible deletions can reduce $G$ to $K_1$. Its reverse is an admissible addition. In particular, a missing edge $uv$ is admissible for addition exactly when $N_G(u,v)\in\mathfrak I_S$. The vertex-only family $\mathfrak I_{SV}$ has the same base case: at each deletion, both the open neighbourhood and the remaining graph must belong to $\mathfrak I_{SV}$.

The I-contractible graphs form the least family $\mathfrak I$ containing $K_1$ and closed under vertex and edge additions and deletions whenever the corresponding neighbourhood belongs to $\mathfrak I$. A graph belongs to $\mathfrak I$ exactly when its clique complex is contractible. If the graph belongs to $\mathfrak I_S$, its clique complex is collapsible. [Topological characterisations and references](bibliography.md)

A cone is a nonempty graph with a vertex adjacent to all other vertices. The family of cones is denoted by $(-1)$-Dis. For $k\geq 0$, a vertex is $k$-dismantlable when its open neighbourhood belongs to $(k-1)$-Dis. A graph belongs to $k$-Dis if successive deletions of such vertices reduce it to $K_1$. Each of these families contains the preceding one and lies in $\mathfrak I_{SV}$. The strict difference between $2$-Dis and $1$-Dis first occurs at order 12. [Representatives](../finite/data/strictly_2dis_12.tsv)

## Reading Table 2

The [mathematical CSV](../data/cardinalities.csv) records the order, the universe of connected graphs and twelve counts per row. Each count is taken up to isomorphism. Orders 3–13 are unrestricted. Every count at order 14 is restricted to graphs without a $K_4$.

| Columns | Meaning |
|---|---|
| `connected`, `chi1` | Size of the universe and number of graphs whose clique complex has Euler characteristic one |
| `acyclic_F2`, `acyclic_Z` | Sizes of $\mathcal A_{\mathbb F_2}$ and $\mathcal A_{\mathbb Z}$ in that universe |
| `I`, `I_S`, `I_SV` | Counts for $\mathfrak I$, $\mathfrak I_S$ and $\mathfrak I_{SV}$ |
| `3_Dis`, `2_Dis`, `1_Dis`, `0_Dis`, `cones` | Counts for each dismantling level from $3$-Dis through $(-1)$-Dis |

The CSV gives separate columns even when the corresponding counts agree. In particular, every $\mathbb F_2$-acyclic graph outside $\mathfrak I_S$ in the stated universes either has a certificate of I-contractibility or has first integral homology $\mathbb Z/3$. Thus integral acyclicity and I-contractibility coincide in these universes. There are three torsion cases at order 13 and 625 in the $K_4$-free row of order 14. The generator for the printed table checks the equalities before combining the columns. [Numerical sources](../data/README.md) · [Verification by result](verification-scope.md)
