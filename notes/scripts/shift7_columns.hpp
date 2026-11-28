#ifndef SHIFT7_COLUMNS_HPP
#define SHIFT7_COLUMNS_HPP

#include <algorithm>
#include <array>
#include <cstdint>

using Count = std::uint64_t;
using Gaps = std::array<Count, 10>;

// Traverse the right-to-left output runs at odd width, including the middle column.
template<class Emit>
inline void digit_runs(const Gaps& gaps, int shift, const Emit& emit) {
    int carry = 0;
    auto write_run = [&](int coefficient, Count remaining) {
        while (remaining > 0) {
            int value = coefficient + carry;
            int next_carry = value < 0 ? -1 : value / 10;
            int digit = value - 10 * next_carry;
            if (carry == next_carry) {
                emit(digit, remaining);
                return;
            }
            emit(digit, 1);
            --remaining;
            carry = next_carry;
        }
    };
    for (int d = 9; d >= 0; --d) write_run(shift - d, gaps[d]);
    write_run(shift, 1);
    for (int d = 0; d < 10; ++d) write_run(shift + d, gaps[d]);
}

inline Gaps digit_histogram(const Gaps& gaps, int shift) {
    Gaps digits{};
    digit_runs(gaps, shift, [&](int d, Count k) { digits[d] += k; });
    return digits;
}

inline Gaps paired_gaps(Gaps digits, Count half_width) {
    Gaps result{};
    int lower = 0, upper = 9;
    Count remaining = half_width;
    while (remaining > 0) {
        while (digits[lower] == 0) ++lower;
        while (digits[upper] == 0) --upper;
        Count pairs = std::min({remaining, digits[lower], digits[upper]});
        result[upper-lower] += pairs;
        digits[lower] -= pairs;
        digits[upper] -= pairs;
        remaining -= pairs;
    }
    return result;
}

inline Gaps next_gaps(const Gaps& gaps, int shift, Count half_width) {
    return paired_gaps(digit_histogram(gaps, shift), half_width);
}

#endif
