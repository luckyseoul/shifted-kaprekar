// Period, entry time and cycle identity from an undirected graph specified by the width.
#include "shift7_columns.hpp"
#include <charconv>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using Index = std::size_t;
constexpr Index none = std::numeric_limits<Index>::max();
using Pair = std::pair<int, int>;

struct HashGaps {
    std::size_t operator()(const Gaps& z) const {
        std::uint64_t hash = 14695981039346656037ULL;
        for (auto k : z) hash = (hash ^ k) * 1099511628211ULL;
        return static_cast<std::size_t>(hash);
    }
};

struct Chart {
    Gaps base;
    std::vector<Pair> pairs;
    Count base_width() const { return std::accumulate(base.begin(), base.end(), Count{0}); }
};

// A larger chart covers this entire smaller one when the base histogram difference
// is a nonnegative sum of its directions. Distinct pairs have disjoint digit sets.
bool covers(const Chart& larger, const Chart& smaller) {
    if (!std::includes(larger.pairs.begin(), larger.pairs.end(), smaller.pairs.begin(), smaller.pairs.end())) return false;
    Gaps excess{};
    for (int i = 0; i < 10; ++i) {
        if (larger.base[i] > smaller.base[i]) return false;
        excess[i] = smaller.base[i] - larger.base[i];
    }
    for (auto [i, j] : larger.pairs) {
        if (i == j ? excess[i] % 2 != 0 : excess[i] != excess[j]) return false;
        excess[i] = excess[j] = 0;
    }
    return excess == Gaps{};
}

std::array<std::vector<Chart>, 2> carry_charts() {
    std::array<std::vector<Chart>, 2> charts;
    // Mask 0 is empty and mask 1 describes a repdigit.
    for (int mask = 2; mask < 1024; ++mask) {
        Gaps support{};
        for (int d = 0; d < 10; ++d) support[d] = (mask >> d) & 1;
        bool large = support[8] || support[9];
        if (!large && support[7] && (support[1] || support[2])) continue;
        Chart chart{digit_histogram(support, 7), {}};
        for (int d = 0; d < 10; ++d) {
            if (!support[d]) continue;
            int low = large && d >= 7 ? 16-d : 7-d;
            int high = d >= 3 ? d-2 : 7+d;
            chart.pairs.push_back(std::minmax(low, high));
        }
        auto& pairs = chart.pairs;
        std::sort(pairs.begin(), pairs.end());
        pairs.erase(std::unique(pairs.begin(), pairs.end()), pairs.end());
        if (pairs.size() > 5) throw std::logic_error("more than five free multiplicities");
        charts[large ? 0 : 1].push_back(std::move(chart));
    }
    for (auto& group : charts) {
        std::sort(group.begin(), group.end(), [](const Chart& a, const Chart& b) {
            if (a.base_width() != b.base_width()) return a.base_width() < b.base_width();
            return a.pairs.size() > b.pairs.size();
        });
        std::vector<Chart> kept;
        for (auto& candidate : group) {
            if (std::none_of(kept.begin(), kept.end(), [&](auto& other) { return covers(other, candidate); }))
                kept.push_back(std::move(candidate));
        }
        group = std::move(kept);
    }
    return charts;
}

template<class Visit>
void compositions(const std::vector<Pair>& directions, Index at, Count left, Gaps& h, const Visit& visit) {
    auto [i, j] = directions[at];
    if (at+1 == directions.size()) {
        h[i] += left;
        h[j] += left;
        visit(h);
        h[i] -= left;
        h[j] -= left;
        return;
    }
    for (Count k = 0;; ++k) {
        compositions(directions, at+1, left-k, h, visit);
        if (k == left) break;
        ++h[i];
        ++h[j];
    }
    h[i] -= left;
    h[j] -= left;
}

class Vertices {
    std::unordered_map<Gaps, Index, HashGaps> ids;
public:
    std::vector<const Gaps*> states;  // unordered_map element addresses survive rehash
    void add(const Gaps& z) {
        auto [it, inserted] = ids.emplace(z, states.size());
        if (inserted) states.push_back(&it->first);
    }
    Index index(const Gaps& z) const { return ids.at(z); }
};

void build_vertices(Count n, Vertices& vertices) {
    const Count m = n/2;
    auto charts = carry_charts();
    std::unordered_set<Gaps, HashGaps> small_images;
    for (Index group = 0; group < charts.size(); ++group) {
        for (const auto& chart : charts[group]) {
            auto h = chart.base;
            Count base_width = chart.base_width();
            if (base_width > n) continue;
            compositions(chart.pairs, 0, (n-base_width)/2, h, [&](const Gaps& hist) {
                // In the small-source group only outputs of digit span <= 7 are needed.
                if (group == 1 && ((hist[0] && (hist[8] || hist[9])) || (hist[1] && hist[9]))) return;
                Gaps z = paired_gaps(hist, m);
                if (z[0] == m) throw std::logic_error("unexpected repdigit image");
                if (group == 0) vertices.add(z);
                if (!z[8] && !z[9]) small_images.insert(z);
            });
        }
    }
    for (const auto& z : small_images) vertices.add(next_gaps(z, 7, m));
}

class Components {
    std::vector<Index> parent, size;
public:
    explicit Components(Index n) : parent(n), size(n, 1) { std::iota(parent.begin(), parent.end(), Index{0}); }
    Index root(Index i) {
        while (i != parent[i]) {
            parent[i] = parent[parent[i]];
            i = parent[i];
        }
        return i;
    }
    bool join(Index x, Index y) {
        x = root(x);
        y = root(y);
        if (x == y) return false;
        if (size[x] < size[y]) std::swap(x, y);
        parent[y] = x;
        size[x] += size[y];
        return true;
    }
};

class Forest {
    struct Link { Index to, next; };
    std::vector<Index> head;
    std::vector<Link> links;
    void append(Index x, Index y) {
        links.push_back({y, head[x]});
        head[x] = links.size()-1;
    }
public:
    explicit Forest(Index n) : head(n, none) { links.reserve(2*(n-1)); }
    void add(Index x, Index y) { append(x, y); append(y, x); }
    template<class Visit>
    void distances(Index start, const Visit& visit) const {
        struct Frame { Index vertex, previous, distance; };
        std::vector<Frame> stack{{start, none, 0}};
        while (!stack.empty()) {
            auto f = stack.back();
            stack.pop_back();
            visit(f.vertex, f.distance);
            for (Index i = head[f.vertex]; i != none; i = links[i].next) {
                Index y = links[i].to;
                if (y != f.previous) stack.push_back({y, f.vertex, f.distance+1});
            }
        }
    }
};

Gaps marked_state(Count m) {
    if (m >= 24) {
        Gaps fourth{6, m-23, 4, 2, 3, 2, 2, 2, 0, 2};
        return next_gaps(fourth, 7, m);
    }
    // Small widths are available for independent tests of the 2P probe.
    Gaps uniform{};
    uniform[2] = m;
    Gaps z = next_gaps(uniform, 0, m);
    for (int i = 0; i < 5; ++i) z = next_gaps(z, 7, m);
    return z;
}

std::vector<std::pair<int, Count>> word_runs(const Gaps& z, int shift) {
    std::vector<std::pair<int, Count>> word;
    digit_runs(z, shift, [&](int d, Count k) {
        if (!word.empty() && word.back().first == d) word.back().second += k;
        else word.emplace_back(d, k);
    });
    return word;
}

// This is needed only if the common sixth word is already cyclic. Check the five
// preceding steps and the original word itself against the known cycle.
Index early_entry(Count m, bool spread, const std::unordered_set<Gaps, HashGaps>& cycle) {
    Gaps original{};
    original[2] = m;
    if (spread) {
        original[2] -= 2;
        original[1] = original[3] = 1;
    }
    Gaps z = next_gaps(original, 0, m);
    if (cycle.count(z)) {
        for (const auto& prev : cycle) {
            if (next_gaps(prev, 7, m) == z) return word_runs(prev, 7) == word_runs(original, 0) ? 0 : 1;
        }
        throw std::logic_error("missing cyclic predecessor");
    }
    for (Index t = 2; t <= 6; ++t) {
        z = next_gaps(z, 7, m);
        if (cycle.count(z)) return t;
    }
    throw std::logic_error("sixth word was expected to be cyclic");
}

void print_gaps(const char* label, const Gaps& z) {
    std::cout << label;
    for (Index i = 0; i < z.size(); ++i) std::cout << (i ? "," : "") << z[i];
    std::cout << '\n';
}

void solve(Count n, bool print_edges) {
    Vertices vertices;
    build_vertices(n, vertices);
    const auto& states = vertices.states;
    Index s = vertices.index(marked_state(n/2));
    if (print_edges) {
        std::cout << states.size() << ' ' << s << '\n';
        for (const auto* z : states) std::cout << vertices.index(next_gaps(*z, 7, n/2)) << '\n';
        return;
    }
    Components pieces(states.size());
    Forest forest(states.size());
    std::vector<std::pair<Index, Index>> omitted;
    // This order is independent of the marked state. Each edge is inspected once.
    for (Index x = 0; x < states.size(); ++x) {
        Index y = vertices.index(next_gaps(*states[x], 7, n/2));
        if (pieces.join(x, y)) forest.add(x, y);
        else omitted.emplace_back(x, y);
    }
    Index marked_root = pieces.root(s);
    std::vector<Index> from_u(states.size());
    std::map<Index, Index> spectrum;
    Index period = 0, tail = 0, anchor = none, entry = none, two_time = 0, spread_time = 0;
    for (auto [u, v] : omitted) {
        forest.distances(u, [&](Index x, Index distance) { from_u[x] = distance; });
        Index length = from_u[v];
        ++spectrum[length+1];
        if (pieces.root(u) != marked_root) continue;
        period = length+1;
        Index from_v_to_s = 0;
        // Along [u,v], distance from u labels each vertex uniquely, in order.
        std::vector<Index> path(period);
        forest.distances(v, [&](Index x, Index dv) {
            if (x == s) from_v_to_s = dv;
            if (from_u[x]+dv != length) return;
            path[from_u[x]] = x;
            if (anchor == none || *states[x] < *states[anchor]) anchor = x;
        });
        tail = (from_u[s]+from_v_to_s-length)/2;
        entry = path.at(from_u[s]-tail);
        two_time = spread_time = 6+tail;
        if (tail == 0) {
            std::unordered_set<Gaps, HashGaps> cycle;
            for (Index id : path) cycle.insert(*states[id]);
            two_time = early_entry(n/2, false, cycle);
            if (n >= 49) spread_time = early_entry(n/2, true, cycle);
        }
    }
    if (entry == none || anchor == none) throw std::logic_error("missing marked component");
    std::cout << "width=" << n << " vertices=" << states.size() << " components=" << omitted.size()
              << " steps_after_six=" << tail << " period=" << period << " steps_from_2P=" << two_time;
    if (n >= 49) std::cout << " steps_from_S=" << spread_time;
    std::cout << '\n';
    print_gaps("entry_gaps=", *states[entry]);
    print_gaps("least_cycle_gaps=", *states[anchor]);
    std::cout << "spectrum=";
    bool first = true;
    for (auto [p, count] : spectrum) {
        if (!first) std::cout << ',';
        std::cout << p << ':' << count;
        first = false;
    }
    std::cout << '\n';
}

int main(int argc, char** argv) {
    try {
        bool print_edges = argc == 3 && std::string_view(argv[2]) == "--edges";
        if (argc != 2 && !print_edges) throw std::invalid_argument("usage: shift7_width_graph ODD_WIDTH [--edges]");
        std::string_view arg(argv[1]);
        Count n = 0;
        auto stop = arg.data()+arg.size();
        auto result = std::from_chars(arg.data(), stop, n);
        if (result.ec != std::errc{} || result.ptr != stop || n < 5 || n%2 != 1)
            throw std::invalid_argument("provide an odd width of at least five");
        solve(n, print_edges);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
