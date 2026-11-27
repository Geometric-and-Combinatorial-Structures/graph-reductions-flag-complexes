# Verification by result

The article *Graph reductions and the topology of flag complexes* combines constructions on individual graphs with counts of isomorphism classes. The constructions can be reconstructed from the deposited edge lists. To verify a minimum order, their certificates must also be read alongside the enumeration of smaller graphs. This guide identifies the inputs to each part of the argument. [Finite reproduction](reproduction.md) · [Full enumeration](full-reproduction.md)

## The article

| Location | Assertion | How to check it |
|---|---|---|
| Theorem 3.1 | The three graphs of order 13 have first integral homology $\mathbb Z/3$ and are acyclic over $\mathbb F_2$. | Reconstruct the degree-three disc presentation and the two admissible additions. Compare first homology with the integer matrix of triangle relations. [Certificates](../finite/certificates/README.md) |
| Proposition 3.2 | Odd torsion in the first homology of a flag complex requires at least 13 vertices. | The lower bound uses published results of Adamaszek and Katzman. The finite check recovers the $\mathbb Z/2$ first homology of the four specified order-11 examples. The graph in Theorem 3.1 attains the bound. [References](bibliography.md) |
| Theorem 3.3 and Propositions 3.4–3.5 | The three graphs of order 14 belong to $\mathfrak I\setminus\mathfrak I_S$ and their clique complexes are non-collapsible. | Inspect every vertex and edge neighbourhood, replay a reduction of each one-edge extension, and check the triangle incidences that rule out an initial elementary collapse. [Labelled graphs](examples.md) |
| Propositions 4.1–4.3 | The membership recursions terminate and generation covers the required isomorphism classes. | The article gives the proofs. An additional calculation compares the C implementation with direct recursions on every labelled graph through order five. [Recurrence comparison](../verification/current_recurrences/README.md) |
| Lemmas 4.4–4.6 and Theorem 5.2 | Exactly 51 $\mathbb F_2$-acyclic $K_4$-free graphs of order 14 have no admissible deletion. | The cut-vertex argument uses the [643 connected graphs in the small $K_4$-free universe](../data/local_K4/README.md). The degree bounds and 2-connectedness justify the restricted enumeration with `geng -k -C -d4 -D12`. The unrestricted-by-degree $K_4$-free census supplies the full order-14 row. [Enumeration commands](full-reproduction.md) |
| Table 2 and Theorems 5.1–5.2 | The first exceptions occur at orders 13 and 14. Exactly eight $K_4$-free graphs of order 14 belong to $\mathfrak I\setminus\mathfrak I_S$, and the minimum size among them is 44 edges. | Check the complete enumeration totals, identify the three exceptions at order 13, and compare the eight positive certificates at order 14 with the classes obtained from the three I-contractible initial graphs. The [eight labelled reduction sequences](../data/eight-extension-reductions.json) exhibit one admissible extension for each graph. [Table inputs](../data/README.md) |
| Proposition 5.3 and Corollary 5.4 | The integral acyclicity and I-contractibility counts agree in each table row. The examples attain the stated minimum orders. | After the positive certificates, the remaining $\mathbb F_2$-acyclic graphs outside $\mathfrak I_S$ consist of three order-13 and 625 $K_4$-free order-14 graphs. The integer boundary matrices give $H_1\cong\mathbb Z/3$ in every case. [Homology checks](../tools/homology/README.md) |

The 0-Dis entry at order 10 can also be recovered by vertex domination or by solving the one-cop pursuit game. Both methods give 2,258,314 classes. [Programs and commands](../verification/cop-win-10/)

The counts at orders 3–13 concern all connected graphs. All columns at order 14 concern connected $K_4$-free graphs. The archived census records give the aggregate counters, the number of residues covered and the lists of exceptions. Fresh graph generation is a separate procedure. Both the large enumerations and their historical repetitions use versions of the same classifier. The retained aggregates, input identities and exceptional graphs support comparisons with a new run. [Small-order sources](small-order-provenance.md) · [Enumeration records and resource use](../finite/provenance/README.md)

## The supplement

| Location | Finite calculation |
|---|---|
| Sections 2–3 | Check an admissible path to each of the 2,271 pairwise non-isomorphic classes, membership outside $\mathfrak I_S$, and integral first homology. Regenerate the entire union from the 51 initial graphs, or test its closure by examining every missing edge of every representative. [Closure verification](../verification/closures51/README.md) |
| Sections 3–5 and Table 1 | Reconstruct the 51 unfoldings. For each component, count the faces, recover the vertex links and read the boundary words. Compute first homology of the original clique complex separately. [Unfoldings](../finite/data/unfolding_components.json) |
| Section 6 and Table 2 | Apply both dismantlability recursions to the 20 representatives and compare their isomorphism classes. Completeness and minimum order follow from the corresponding columns of the article's table. [Catalogue](../finite/data/strictly_2dis_12.tsv) |
| Section 7 and Table 3 | Identify all 32 triangles of the 15-vertex example, check the two labellings and replay the 16 deletions after the admissible edge addition. [Label correspondence](../finite/data/D15_label_correspondence.tsv) |

The LaTeX table fragments used for comparison agree with both papers. The article and the supplement each have a Table 2, with distinct contents as indicated above. [Article tables](../reference/article/tables/) · [Supplement tables](../reference/supplement/tables/)
