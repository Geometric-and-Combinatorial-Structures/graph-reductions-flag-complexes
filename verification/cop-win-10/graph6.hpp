#pragma once

#include <array>
#include <cstdint>
#include <cstdio>
#include <cstring>

constexpr unsigned order = 10;
constexpr unsigned all = (1u << order) - 1;
using Neighbourhoods = std::array<unsigned, order>;

template <typename Predicate>
int count_graphs(int argc, char** argv, Predicate predicate) {
    bool emit = argc == 2 && std::strcmp(argv[1], "--positive") == 0;
    if (argc != 1 && !emit) return 1;
    std::uint64_t total = 0, positive = 0;
    char line[64];
    while (std::fgets(line, sizeof(line), stdin)) {
        if (std::strlen(line) != 10 || line[0] != 'I' || line[9] != '\n') return 2;
        for (int i = 1; i <= 8; ++i) if (line[i] < 63 || line[i] > 126) return 3;
        Neighbourhoods closed;
        for (unsigned i = 0; i < order; ++i) closed[i] = 1u << i;
        unsigned bit = 0;
        for (unsigned v = 1; v < order; ++v) {
            for (unsigned u = 0; u < v; ++u, ++bit) {
                if ((line[1 + bit / 6] - 63) & (1u << (5 - bit % 6))) {
                    closed[u] |= 1u << v;
                    closed[v] |= 1u << u;
                }
            }
        }
        bool result = predicate(closed);
        if (emit && result && std::fputs(line, stdout) == EOF) return 4;
        ++total;
        positive += result;
    }
    if (std::ferror(stdin)) return 5;
    std::FILE* destination = emit ? stderr : stdout;
    if (std::fprintf(destination, "%llu %llu\n",
                     static_cast<unsigned long long>(total),
                     static_cast<unsigned long long>(positive)) < 0) return 6;
    return std::fflush(stdout) == 0 ? 0 : 7;
}
