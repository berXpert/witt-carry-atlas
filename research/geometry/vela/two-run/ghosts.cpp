// Direct local ghosts, accumulating one output coordinate into all later ghosts.
// C++17 + GMP. Input: low-to-high word, center (0 or 1), inclusive cap.
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

#ifdef NDEBUG
#error Require exact division checks
#endif

using I = int64_t;
using U = uint64_t;
using W = __uint128_t;
using Poly = std::vector<U>;
I power[31] = {1};

void trim(Poly& a) {
    while (!a.empty() && !a.back()) a.pop_back();
}

// Multiply nonnegative vectors by radix packing. Keep only the required prefix.
template<class T>
Poly mul(const Poly& a, const Poly& b, size_t n, U mod) {
    std::vector<T> digits(n);
    mpz_t x, y;
    mpz_inits(x, y, nullptr);
    auto set = [&](mpz_t v, const Poly& in) {
        size_t count = std::min(n, in.size());
        std::copy_n(in.begin(), count, digits.begin());
        mpz_import(v, count, -1, sizeof(T), 0, 0, digits.data());
    };
    set(x, a);
    if (&a == &b) mpz_mul(y, x, x);
    else {
        set(y, b);
        mpz_mul(y, x, y);
    }
    mpz_fdiv_r_2exp(y, y, n*8*sizeof(T));
    size_t used;
    mpz_export(digits.data(), &used, -1, sizeof(T), 0, 0, y);
    mpz_clears(x, y, nullptr);
    Poly result(used);
    for (size_t i = 0; i < used; ++i) result[i] = digits[i] % mod;
    trim(result);
    return result;
}

Poly multiply(const Poly& a, const Poly& b, size_t cap, U m) {
    if (a.empty() || b.empty()) return {};
    size_t n = std::min(cap+1, a.size()+b.size()-1);
    W bound = W(std::min({n, a.size(), b.size()})) * (m-1) * (m-1);
    if (bound <= UINT16_MAX) return mul<uint16_t>(a, b, n, m);
    if (bound <= UINT32_MAX) return mul<uint32_t>(a, b, n, m);
    if (bound <= UINT64_MAX) return mul<U>(a, b, n, m);
    assert(bound < (W(1)<<119));
    return mul<W>(a, b, n, m);
}

// From age r-1 to r. Use one common divisor on the entire complement
// of the multiples of s. All coefficients in the returned row are ordinary
// residues modulo 3^(r+1), including those at multiples of s.
Poly advance(const Poly& a, int r, size_t cap) {
    if (a.empty()) return {};
    const U m = power[r+1], s = power[r/2], factor = power[r-r/2];
    cap = std::min(cap, 3*(a.size()-1));
    Poly b;
    for (size_t k = 0; k < a.size(); k += s) b.push_back(a[k]);
    trim(b);
    Poly sq = multiply(b, b, cap/s, m);
    Poly diag = multiply(sq, b, cap/s, m);
    if (s == 1) return diag;
    Poly out(cap+1);
    for (size_t k = 0; k < diag.size(); ++k) out[k*s] = diag[k];
    for (U& v : sq) v %= s;
    trim(sq);
    if (sq.size() == 1) {
        for (size_t k = 0; k < a.size(); ++k) if (k%s) {
            assert(a[k]%factor == 0);
            out[k] = 3*factor*((a[k]/factor)*sq[0]%s);
        }
    } else if (!sq.empty()) {
        Poly strip;
        for (size_t i = 1; i < std::min<size_t>(a.size(), s); ++i) {
            strip.clear();
            for (size_t k = i; k < a.size(); k += s) {
                assert(a[k]%factor == 0);
                strip.push_back(a[k]/factor);
            }
            trim(strip);
            Poly c = multiply(strip, sq, (cap-i)/s, s);
            for (size_t j = 0; j < c.size(); ++j) out[i+j*s] = 3*factor*c[j];
        }
    }
    trim(out);
    return out;
}

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    std::string w = std::string(argv[1]) + "0";
    const int n = w.size(), center = std::stoi(argv[2]);
    const size_t cap = std::stoul(argv[3]);
    assert(n <= 29 && w.find_first_not_of("012") == std::string::npos);
    assert((center == 0 || center == 1) && cap >= 2 && cap <= 8503056);
    for (int i = 1; i <= 30; ++i) power[i] = power[i-1]*3;
    const size_t step = center+1;
    std::vector<std::vector<I>> ghosts(n+1);
    // At zero subtract (1+z)^q from 1+z^q. At one add the even part
    // twice, since the zeroth output is lifted as -1+z and q is odd.
    Poly bin{1,1};
    I constant = 3*center;
    for (int j = 1; j <= n; ++j) {
        constant += power[j]*(w[j-1]=='2' ? -1 : w[j-1]-'0');
        auto& g = ghosts[j];
        g.resize(1+std::min(cap, size_t(power[j]-1))/step);
        g[0] = constant;
        bin = advance(bin, j, cap);
        for (size_t k = 1; k < g.size() && k*step < bin.size(); ++k)
            g[k] = (center ? 2 : -1)*I(bin[k*step]);
    }
    for (int i = 1; i <= n; ++i) {
        auto& g = ghosts[i];
        Poly a(g.size());
        for (size_t k = 0; k < g.size(); ++k) {
            assert(g[k]%power[i] == 0);
            a[k] = (g[k]/power[i]%3+3)%3;
        }
        std::vector<I>().swap(g);
        trim(a);
        if (i == n) {
            std::string answer(cap+1, '0');
            for (size_t k = 0; k < a.size(); ++k) answer[k*step] += a[k];
            std::cout << answer << '\n';
        }
        for (int j = i+1; j <= n && !a.empty(); ++j) {
            auto& h = ghosts[j];
            a = advance(a, j-i, h.size()-1);
            for (size_t k = 0; k < a.size(); ++k) h[k] -= power[i]*I(a[k]);
        }
    }
}
