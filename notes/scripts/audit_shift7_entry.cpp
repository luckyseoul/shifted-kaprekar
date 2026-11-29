// Exhaust the gap states at four widths using separate decimal subtraction and addition.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Counts = std::array<int, 10>;
constexpr std::array<int, 4> widths{49, 51, 55, 57};

Counts literal_image_gaps(const Counts& z, int n) {
    std::array<int, widths.back()> digits{}, output{};
    int pos = 0;
    for (int d = 9; d >= 0; --d) {
        std::fill_n(digits.begin()+pos, z[d], d);
        pos += z[d];
    }
    // The descending gap digits followed by zeros give a realization of z.
    // Work from the units towards the leading digit and discard the final carry.
    int borrow = 0;
    for (int j = 0; j < n; ++j) {
        int value = digits[n-1-j] - digits[j] - borrow;
        borrow = value < 0;
        output[j] = value+10*borrow;
    }
    Counts histogram{};
    int carry = 0;
    for (int j = 0; j < n; ++j) {
        int value = output[j]+7+carry;
        ++histogram[value%10];
        carry = value/10;
    }
    Counts gaps{};
    int low = 0, high = 9, remaining = n/2;
    while (remaining) {
        while (!histogram[low]) ++low;
        while (!histogram[high]) --high;
        int pairs = std::min({remaining, histogram[low], histogram[high]});
        gaps[high-low] += pairs;
        histogram[low] -= pairs;
        histogram[high] -= pairs;
        remaining -= pairs;
    }
    return gaps;
}

void enumerate(int n, const std::vector<Counts>& roots, Counts& z,
               int digit, int left, std::uint64_t& tested) {
    if (digit < 9) {
        for (int k = 0; k <= left; ++k) {
            z[digit] = k;
            enumerate(n, roots, z, digit+1, left-k, tested);
        }
        return;
    }
    z[9] = left;
    if (z[0] == n/2) return;
    const Counts next = literal_image_gaps(z, n);
    bool known = false;
    for (const auto& root : roots) {
        bool matches = z[3] && z[6] && z[9];
        for (int i = 0; i < 5; ++i)
            matches = matches && z[i]+z[9-i] == root[i]+root[9-i];
        if (matches != (next == root)) throw std::runtime_error("entrance mismatch");
        known |= next == root;
    }
    if (next == z && !known) throw std::runtime_error("unlisted fixed point");
    ++tested;
}

int main() {
    std::map<int, std::vector<Counts>> roots;
    std::string line;
    while (std::getline(std::cin, line)) {
        if (line.empty() || line.front() == '#') continue;
        std::istringstream row(line);
        int n;
        char regime;
        Counts z{};
        if (!(row >> n >> regime)) throw std::runtime_error("bad archive row");
        for (int& k : z)
            if (!(row >> k) || k < 0) throw std::runtime_error("bad gap count");
        if (std::accumulate(z.begin(), z.end(), 0) != n/2)
            throw std::runtime_error("gap vector has the wrong width");
        roots[n].push_back(z);
    }
    for (int n : widths) {
        if (roots[n].empty()) throw std::runtime_error("missing fixed points in stdin");
        Counts z{};
        std::uint64_t tested = 0, total = 1;
        enumerate(n, roots[n], z, 0, n/2, tested);
        for (int i = 1; i <= 9; ++i) total = total*(n/2+i)/i;
        if (tested != total-1) throw std::runtime_error("wrong domain size");
        std::cout << n << " " << tested << " verified\n";
    }
}
