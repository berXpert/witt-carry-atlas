// Binary homogeneous ghost calculation, no recurrence for the differences.
// Output: level and one bit string per six-bit word in increasing integer order.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

namespace {
constexpr int end_level = 381;
constexpr int width = 120;
constexpr int top = end_level + width;  // final retained z exponent, inclusive
constexpr int ages = 8;
constexpr int scale = 1 << ages;
static_assert(scale <= top && top < 2 * scale);
using Poly = std::array<uint32_t, top + 1>;

void check(bool ok) {
    if (!ok) {
        std::fputs("ghost check failed\n", stderr);
        std::exit(1);
    }
}

// All retained bits survive unsigned wraparound.
Poly square(const Poly& a) {
    Poly b{};
    for (int i = 0; i <= top; ++i) {
        if (!a[i]) continue;
        for (int j = 0; j <= top-i; ++j)
            b[i+j] += a[i]*a[j];
    }
    return b;
}

// A_j = 256 ((1+z)^(2^j) - 1) / 2^j modulo 512.
auto binomial_rows() {
    std::array<Poly, 2*ages + 3> rows{};
    rows[0][1] = scale;
    for (int j = 0; j < int(rows.size())-1; ++j) {
        auto delta = square(rows[j]);
        for (int k = 0; k <= top; ++k) {
            uint32_t numerator = delta[k] << j;
            check(numerator % (2*scale) == 0);
            rows[j+1][k] = (rows[j][k] + numerator/(2*scale)) % (2*scale);
        }
    }
    return rows;
}

const auto direct = binomial_rows();
using Output = std::array<std::array<char, top+2>, end_level+1>;
Output data[64];

void calculate(int word) {
    // Bit 0 is the first positive Witt digit. All digits after bit 5 vanish.
    std::array<Poly, ages> past{};
    for (int n = 1; n <= end_level; ++n) {
        Poly ghost = direct[n < int(direct.size()) ? n : int(direct.size())-1];
        if (n <= ages) {
            int q = 1 << n;
            ghost[q] -= (scale/q)*(1+2*(word % q));
        }
        for (int h = (n <= ages ? n-1 : ages); h >= 1; --h) {
            Poly power = square(past[h-1]);
            for (int d = 0; d <= top; ++d) {
                ghost[d] += power[d]*(scale >> h);
                if (h < ages) past[h][d] = power[d] % (2*scale);
            }
        }
        for (int d = 0; d <= top; ++d) {
            check(ghost[d] % scale == 0);
            past[0][d] = (ghost[d]/scale) & 1;
            data[word][n][d] = char('0' + past[0][d]);
        }
        check(past[0][0] == 0 && past[0][1] == 1);
    }
}
} // namespace

int main() {
    for (int w = 0; w < 64; ++w) calculate(w);
    for (int n = 1; n <= end_level; ++n) {
        std::printf("%d", n);
        for (const auto& word : data) std::printf(" %s", word[n].data());
        std::puts("");
    }
}
