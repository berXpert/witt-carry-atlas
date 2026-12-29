// Complete each necessary dual support to fourteen sites. Maintain the
// eight column ranks by extending and rolling back echelon bases.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>

using Bits = std::uint64_t;
struct Column {
    Bits a, b; // disjoint bitsets for residues 1, 2
};

struct Basis {
    Column columns[60]{}, pivots[60]{};
    int rank = 0;
    int add(int i) {
        auto [a,b] = columns[i];
        while (a | b) {
            int j = __builtin_ctzll(a | b);
            if (!(a >> j & 1)) std::swap(a,b);
            auto [c,d] = pivots[j];
            if (!(c | d)) {
                pivots[j] = {a,b};
                ++rank;
                return j;
            }
            Bits zero = ~(a | b), other = ~(c | d);
            // Subtract the normalized pivot column over F3.
            Bits first = (a & other) | (b & c) | (zero & d);
            b = (b & other) | (a & d) | (zero & c);
            a = first;
        }
        return -1;
    }
    void undo(int j) {
        if (j >= 0) {
            pivots[j] = {};
            --rank;
        }
    }
};

struct Degree {
    Basis C, K;
    int target;
} levels[4];

std::set<Bits> survivors;
void extend(Bits mask, int start, int left) {
    // A further site increases each rank difference by at most one.
    for (const auto &d : levels)
        if (d.C.rank - d.K.rank + left < d.target) return;
    if (!left) {
        survivors.insert(mask);
        return;
    }
    for (int i=start; i<60; ++i) {
        Bits bit = Bits(1) << i;
        if (mask & bit) continue;
        int c[4], k[4];
        for (int j=0; j<4; ++j) {
            auto &d = levels[j];
            c[j] = d.C.add(i);
            k[j] = d.K.add(i);
        }
        extend(mask | bit,i+1,left-1);
        for (int j=0; j<4; ++j) {
            levels[j].C.undo(c[j]);
            levels[j].K.undo(k[j]);
        }
    }
}

int main() {
    for (auto &d : levels) {
        std::cin >> d.target;
        for (Basis *space : {&d.C,&d.K})
            for (auto &v : space->columns) std::cin >> v.a >> v.b;
    }
    Bits base;
    while (std::cin >> base) {
        int left = 14 - __builtin_popcountll(base);
        assert(left >= 0 && (base >> 60) == 0);
        for (auto &d : levels) {
            for (Basis *space : {&d.C,&d.K}) {
                space->rank = 0;
                for (auto &v : space->pivots) v = {};
                for (int i=0; i<60; ++i)
                    if (base >> i & 1) space->add(i);
            }
        }
        extend(base,0,left);
    }
    assert(std::cin.eof());
    for (Bits mask : survivors) std::cout << mask << '\n';
}
