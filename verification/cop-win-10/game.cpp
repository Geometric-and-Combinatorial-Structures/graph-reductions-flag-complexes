#include "graph6.hpp"

bool one_cop_wins(const Neighbourhoods& closed) {
    // wins[c] contains robber positions already won with the robber to move.
    Neighbourhoods wins;
    for (unsigned c = 0; c < order; ++c) wins[c] = 1u << c;
    for (;;) {
        Neighbourhoods next;
        for (unsigned c = 0; c < order; ++c) {
            unsigned covered = 0;
            for (unsigned moves = closed[c]; moves; moves &= moves - 1)
                covered |= wins[__builtin_ctz(moves)];
            // A robber can evade this round if some move goes outside covered.
            unsigned evade = 0;
            for (unsigned moves = all ^ covered; moves; moves &= moves - 1)
                evade |= closed[__builtin_ctz(moves)];
            next[c] = all ^ evade;
            if (next[c] == all) return true;
        }
        if (wins == next) return false;
        wins = next;
    }
}

int main(int argc, char** argv) {
    return count_graphs(argc, argv, one_cop_wins);
}
