// Exact orbit of the two merged balanced starts, using constant auxiliary memory.
#include "shift7_columns.hpp"
#include <charconv>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string_view>

struct Orbit {
    Count steps_from_merger;
    Count period;
    Gaps entry;
};

Orbit merged_orbit(Count width) {
    Count m = width / 2;
    Gaps uniform{};
    uniform[2] = m;
    Gaps start = next_gaps(uniform, 0, m);  // gap counts of the ordinary output 2P
    auto step = [m](const Gaps& z) { return next_gaps(z, 7, m); };
    for (int i = 0; i < 5; ++i) start = step(start);
    // Applying the shifted numerical output to this fifth gap state gives the merger.
    // That output is injective on gap states, preserving all later equality times.
    Gaps anchor = start, runner = step(start);
    Count block = 1, period = 1;
    while (anchor != runner) {
        if (period == block) {
            anchor = runner;
            if (block > std::numeric_limits<Count>::max() / 2)
                throw std::overflow_error("cycle search exceeded its 64-bit counter");
            block *= 2;
            period = 0;
        }
        runner = step(runner);
        ++period;
    }
    anchor = runner = start;
    for (Count i = 0; i < period; ++i) runner = step(runner);
    Count tail = 0;
    while (anchor != runner) {
        anchor = step(anchor);
        runner = step(runner);
        ++tail;
    }
    return {tail, period, anchor};
}

Count parse_width(std::string_view arg) {
    Count n = 0;
    auto last = arg.data() + arg.size();
    auto result = std::from_chars(arg.data(), last, n);
    if (result.ec != std::errc{} || result.ptr != last || n < 49 || n % 2 == 0)
        throw std::invalid_argument("widths must be odd integers of at least 49");
    return n;
}

int main(int argc, char** argv) {
    try {
        if (argc < 2 || argc > 3) throw std::invalid_argument("usage: shift7_merged_orbit FIRST [LAST]");
        Count first = parse_width(argv[1]);
        Count last = argc == 3 ? parse_width(argv[2]) : first;
        if (last < first) throw std::invalid_argument("LAST must be at least FIRST");
        std::cout << "width,steps_from_merger,period,fixed_gap_counts\n";
        for (Count n = first;; n += 2) {
            auto orbit = merged_orbit(n);
            std::cout << n << ',' << orbit.steps_from_merger << ',' << orbit.period << ',';
            if (orbit.period == 1) {
                for (int d = 0; d < 10; ++d) {
                    if (d) std::cout << ' ';
                    std::cout << orbit.entry[d];
                }
            }
            std::cout << '\n';
            if (n == last) break;
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
