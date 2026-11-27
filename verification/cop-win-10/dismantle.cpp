#include "graph6.hpp"

bool dismantlable(const Neighbourhoods& closed) {
    unsigned active = all;
    while (active & (active - 1)) {
        unsigned discard = 0;
        for (unsigned v = 0; v < order && !discard; ++v) {
            if (!(active & (1u << v))) continue;
            for (unsigned w = 0; w < order; ++w) {
                if (w == v || !(active & (1u << w))) continue;
                if ((active & closed[v] & ~closed[w]) == 0) {
                    discard = 1u << v;
                    break;
                }
            }
        }
        if (!discard) return false;
        active ^= discard;
    }
    return true;
}

int main(int argc, char** argv) {
    return count_graphs(argc, argv, dismantlable);
}
