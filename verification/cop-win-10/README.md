# Cop-win graphs of order ten

Of the 11,716,571 connected graphs of order ten up to isomorphism, 2,258,314 admit a winning strategy for one cop. This is the order-ten entry in the column for 0-dismantlable graphs in Table 2 of *Graph reductions and the topology of flag complexes*. The same count appears in Table 1 of [Dochtermann et al. (2023)](https://doi.org/10.1016/j.disc.2023.113516). The table on page 72 of [Baird et al. (2014)](https://cdm.ucalgary.ca/article/download/62207/46763) gives 2,258,313. The two programs in this directory determine the complete set of positive classes by separate criteria.

## The two criteria

The first program repeatedly deletes a vertex whose closed neighbourhood is contained in the closed neighbourhood of another remaining vertex. A graph is 0-dismantlable if this process reduces it to a single vertex.

The second program solves the pursuit game directly. Write $D_t(c)$ for the set of robber positions from which a cop at $c$ can force capture in at most $t$ rounds, with the robber to move. Both players may stay at their current vertex. The initial set is $D_0(c)=\{c\}$. A robber position $r$ belongs to $D_{t+1}(c)$ if, for every move $r'\in N[r]$, there is a reply $c'\in N[c]$ with $r'\in D_t(c')$. Iteration to a fixed point gives all winning positions. The cop can choose a winning starting vertex precisely when some $D_t(c)$ contains every vertex. With passing allowed, giving the robber the first move yields the same initial winning criterion.

## Reproduce the count

From this directory, run the following commands in Bash with a C++17 compiler (GCC or Clang), nauty `geng` and `cmp` installed. The two lists of positive graphs occupy about 46 MB. The programs share an order-ten graph6 reader and receive the same enumeration, so their output can be compared line by line.

```bash
set -euo pipefail
GENG=${GENG:-geng}
CXX=${CXX:-g++}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$CXX" -O3 -std=c++17 -Wall -Wextra -pedantic dismantle.cpp -o "$work/dismantle"
"$CXX" -O3 -std=c++17 -Wall -Wextra -pedantic game.cpp -o "$work/game"
"$GENG" -cq 10 | "$work/dismantle" --positive > "$work/folds.g6" 2> "$work/folds.counts"
"$GENG" -cq 10 | "$work/game" --positive > "$work/game.g6" 2> "$work/game.counts"
printf '%s\n' '11716571 2258314' > "$work/expected.counts"
cmp "$work/expected.counts" "$work/folds.counts"
cmp "$work/expected.counts" "$work/game.counts"
cmp "$work/folds.g6" "$work/game.g6"
```

On systems that install the generator as `nauty-geng`, set `GENG=nauty-geng` before running the commands. Without `--positive` each checker writes the numbers of input graphs and positive graphs to standard output.
