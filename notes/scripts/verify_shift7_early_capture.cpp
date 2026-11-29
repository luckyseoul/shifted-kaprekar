// Exact interval sweep over every integer half-width m >= 24. GCC or Clang, C++17.
#include "shift7_columns.hpp"
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <limits>
#include <optional>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = __int128_t;
using End = std::optional<Integer>;  // inclusive offset, null for an unbounded interval

Integer add(Integer a, Integer b) {
    Integer c;
    if (__builtin_add_overflow(a, b, &c)) throw std::overflow_error("addition");
    return c;
}
Integer sub(Integer a, Integer b) {
    Integer c;
    if (__builtin_sub_overflow(a, b, &c)) throw std::overflow_error("subtraction");
    return c;
}
Integer mul(Integer a, Integer b) {
    Integer c;
    if (__builtin_mul_overflow(a, b, &c)) throw std::overflow_error("multiplication");
    return c;
}
std::string decimal(Integer x) {
    if (x < 0) throw std::logic_error("negative width");
    std::string s;
    do { s += char('0'+x%10); x /= 10; } while (x);
    std::reverse(s.begin(), s.end());
    return s;
}

struct Affine { Integer value = 0, slope = 0; };
using State = std::array<Affine, 10>;

Affine operator+(Affine a, Affine b) { return {add(a.value,b.value), add(a.slope,b.slope)}; }
Affine operator-(Affine a, Affine b) { return {sub(a.value,b.value), sub(a.slope,b.slope)}; }
Affine twice(Affine a) { return a+a; }

void nonnegative(Affine a, End& end) {
    if (a.value < 0) throw std::logic_error("invalid branch at its left endpoint");
    if (a.slope < 0) {
        Integer last = a.value/sub(0,a.slope);
        if (!end || last < *end) end = last;
    }
}

struct Chart {
    std::array<int, 10> constant{};
    std::array<std::array<int, 10>, 10> delta{};
};
std::array<Chart, 1024> make_charts() {
    std::array<Chart,1024> charts{};
    for (int mask = 0; mask < 1024; ++mask) {
        Gaps z{};
        for (int d = 0; d < 10; ++d) z[d] = (mask >> d) & 1;
        Gaps base = digit_histogram(z, 7);
        auto& chart = charts[mask];
        std::copy(base.begin(), base.end(), chart.constant.begin());
        for (int d = 0; d < 10; ++d) if (z[d]) {
            ++z[d];
            Gaps plus = digit_histogram(z, 7);
            --z[d];
            for (int i = 0; i < 10; ++i) {
                int v = int(plus[i])-int(base[i]);
                if (v < 0 || v > 2) throw std::logic_error("invalid column increment");
                chart.delta[d][i] = v;
                chart.constant[i] -= v;
            }
        }
    }
    return charts;
}

const auto charts = make_charts();
State next_interval(const State& z, Integer m, End& end) {
    int mask = 0;
    for (int d = 0; d < 10; ++d) {
        if (z[d].value) {
            mask |= 1<<d;
            nonnegative(z[d]-Affine{1,0}, end);
        } else if (z[d].slope) {
            end = 0;
        }
    }
    const Chart& chart = charts[mask];
    State hist{};
    for (int i = 0; i < 10; ++i) hist[i].value = chart.constant[i];
    for (int d = 0; d < 10; ++d) if ((mask >> d) & 1) {
        for (int i = 0; i < 10; ++i) {
            int k = chart.delta[d][i];
            if (k) hist[i] = hist[i] + (k == 1 ? z[d] : twice(z[d]));
        }
    }
    // Each sorted digit boundary crosses the smaller of the two side counts.
    Affine n{add(mul(2,m),1),2}, prefix{};
    std::array<Affine,9> cuts{};
    for (int i = 0; i < 9; ++i) {
        prefix = prefix+hist[i];
        Affine other = n-prefix;
        if (prefix.value < other.value) {
            nonnegative(other-prefix,end);
            cuts[i] = prefix;
        } else {
            nonnegative(prefix-other,end);
            cuts[i] = other;
        }
    }
    std::sort(cuts.begin(),cuts.end(),[](Affine a, Affine b) {
        return a.value == b.value ? a.slope < b.slope : a.value < b.value;
    });
    State result{};
    result[0] = Affine{m,1}-cuts[8];
    result[9] = cuts[0];
    for (int d = 1; d < 9; ++d) {
        result[d] = cuts[9-d]-cuts[8-d];
        nonnegative(result[d],end);
    }
    return result;
}

struct Hit { Integer first; End last; };  // half-widths
class Sweep {
    const int horizon;
    std::vector<Hit> hits;

    void test_equality(const State& z, const State& next, Integer m, End end) {
        End candidate;
        for (int i = 0; i < 10; ++i) {
            Affine diff = next[i]-z[i];
            if (!diff.slope) {
                if (diff.value) return;
                continue;
            }
            Integer rhs = sub(0,diff.value);
            if (rhs % diff.slope) return;
            Integer j = rhs/diff.slope;
            if (j < 0 || (end && j > *end) || (candidate && j != *candidate)) return;
            candidate = j;
        }
        if (candidate) {
            Integer point = add(m,*candidate);
            hits.push_back({point,point});
        } else {
            hits.push_back({m,end ? End{add(m,*end)} : End{}});
        }
    }

    void visit(Integer m, End end, State z, int depth) {
        // At a singleton, ordinary univariate arithmetic is enough for the remaining steps.
        if (end && *end == 0 && m <= (std::numeric_limits<Count>::max()-1)/2) {
            Gaps point{};
            for (int i = 0; i < 10; ++i) point[i] = Count(z[i].value);
            for (int t = depth; t <= horizon; ++t) {
                auto next = next_gaps(point,7,Count(m));
                if (next == point) { hits.push_back({m,m}); return; }
                point = next;
            }
            return;
        }
        for (;;) {
            End piece = end;
            State next = next_interval(z,m,piece);
            if (depth == horizon) test_equality(z,next,m,piece);
            else visit(m,piece,next,depth+1);
            if (piece == end) return;
            Integer advance = add(*piece,1);
            m = add(m,advance);
            if (end) end = sub(*end,advance);
            for (auto& item : z) item.value = add(item.value,mul(advance,item.slope));
        }
    }
public:
    explicit Sweep(int h) : horizon(h) {}
    std::vector<Hit> run() {
        State z{};
        const int base[] = {6,1,4,2,3,2,2,2,0,2};
        for (int i = 0; i < 10; ++i) z[i].value = base[i];
        z[1].slope = 1;
        visit(24,{},z,0);
        return hits;
    }
};

int main(int argc, char** argv) {
    try {
        int h = 48;
        if (argc == 2) {
            std::string word(argv[1]);
            auto result = std::from_chars(word.data(),word.data()+word.size(),h);
            if (result.ec != std::errc{} || result.ptr != word.data()+word.size() || h < 0
                || h == std::numeric_limits<int>::max()) throw std::invalid_argument("invalid horizon");
        } else if (argc != 1) throw std::invalid_argument("usage: verify_shift7_early_capture [gap-horizon]");
        auto hits = Sweep(h).run();
        for (const auto& hit : hits) {
            auto width = [](Integer m) { return decimal(add(mul(2,m),1)); };
            std::cout << width(hit.first);
            if (!hit.last || *hit.last != hit.first)
                std::cout << " through " << (hit.last ? width(*hit.last) : "infinity") << " (odd)";
            std::cout << '\n';
        }
        if (h == 48 && (hits.size() != 2 || hits[0].first != 43 || hits[0].last != End{43}
                        || hits[1].first != 59 || hits[1].last != End{59}))
            throw std::logic_error("unexpected all-width capture set");
        std::cout << "Verified every odd width >= 49 at gap horizon " << h << ".\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n'; return 1;
    }
}
