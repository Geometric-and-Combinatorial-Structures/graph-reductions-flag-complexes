# Finite closures and graph certificates

The supplement starts with the 51 $\mathbb F_2$-acyclic $K_4$-free graphs of order 14 having no admissible vertex or edge. Write $\mathcal S$ for one representative of each class. Along a sequence of admissible edge additions, a graph may first enter $\mathfrak I_S$. All subsequent graphs then belong to $\mathfrak I_S$, since the most recently added edge is admissible for deletion. This observation allows the enumeration to stop at its first entry into that family. [Definitions](results.md)

## The two sets of extensions

For $G\notin\mathfrak I_S$, let $\mathcal N(G)$ consist of the isomorphism classes outside $\mathfrak I_S$ reachable from $G$ by admissible edge additions, including the empty sequence. Let $\mathcal B(G)$ contain the classes in $\mathfrak I_S$ reached in one admissible addition from a representative of $\mathcal N(G)$. Different choices of the last edge can lead to isomorphic graphs.

| Initial graph | $\lvert\mathcal N(G)\rvert$ | $\lvert\mathcal B(G)\rvert$ | $K_4$-free classes in $\mathcal N(G)$ |
|---|---:|---:|---:|
| $G_{14}^a$ | 16 | 32 | 4 |
| $G_{14}^b$ | 10 | 16 | 3 |
| $G_{14}^c$ | 5 | 8 | 1 |

The first and third sets $\mathcal N(G)$ share two classes, and the second is disjoint from both. Their union therefore contains 29 classes in $\mathfrak I\setminus\mathfrak I_S$. Eight are $K_4$-free. The other 21 contain a $K_4$ and give a lower bound for the total number of such classes of order 14. The corresponding sets $\mathcal B(G)$ have four classes in common between the first and third, giving 52 distinct counterexamples to Conjecture 15 of Dochtermann et al. [Individual closures](../finite/data/small_closure_certificates.json) · [Earlier conjecture](bibliography.md)

The union of $\mathcal N(G)$ over all 51 initial graphs has 2,271 classes. The other 48 initial graphs have first integral homology $\mathbb Z/3$. Their admissible extensions retain that homology and account for 2,242 classes in the union. Among the 277 $K_4$-free classes, eight are I-contractible and 269 have first homology $\mathbb Z/3$. The complete $K_4$-free census of order 14 contains 633 $\mathbb F_2$-acyclic classes outside $\mathfrak I_S$. Thus 356 of those classes lie outside this union. [Full catalogue](../finite/data/acyclic_not_strong_14_closure.tsv) · [Regeneration and saturation](../verification/closures51/README.md)

## Surface presentations and first homology

Take one closed copy of each triangle of the original clique complex. Glue sides with matching labels when the original edge lies in precisely two triangles. Each vertex link of the resulting unfolding is a circle or an interval. The components are therefore surfaces, and their boundary words describe the identifications in the quotient.

The 51 graphs yield 48 disc unfoldings, two annuli and one disjoint union of a disc and an annulus. For the 48 discs, the boundary image has a single cycle. Contracting a spanning tree makes the attaching degree visible in the cyclic word. Its absolute value is one for three discs and three for the other 45. The homology recorded in the graph catalogue belongs to the original clique complex. Its distribution over the three types of unfolding is as follows.

| $H_1$ of the original complex | Disc | Annulus | Disc and annulus |
|---|---:|---:|---:|
| $0$ | 3 | 0 | 0 |
| $\mathbb Z/3$ | 45 | 2 | 1 |

The 48 graphs with torsion thus include all three unfoldings with an annular component. [Component counts, boundary words and vertex links](../finite/data/unfolding_components.json)

## Dismantlability and the 15-vertex example

There are 20 classes in $2$-Dis outside $1$-Dis at order 12. The exact recursions check each representative. Subtracting the two counts at order 12 gives completeness, while the equal counts at smaller orders establish minimality. [Representatives and graph invariants](../finite/data/strictly_2dis_12.tsv)

For the earlier 15-vertex example, the missing edge $\{9,12\}$ corresponds to $\{5,7\}$ in Figure 2A of Dochtermann et al. In the repository labelling, the common neighbours of 9 and 12 induce the path $5,10,0,11,7$. After adding this edge, sixteen admissible deletions reduce the graph to one vertex. [Labelling correspondence](../finite/data/D15_label_correspondence.tsv) · [Reduction sequences](../finite/certificates/certificate_replay.json)
