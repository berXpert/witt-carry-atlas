// Balanced cubics and products with checked rounding.
#ifndef EXACT
#include <Accelerate/Accelerate.h>
#endif
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
#define main scanner_main
#include "../ancestry/scan.cpp"
#undef main
int m;
vector<pair<int, int>> intervals;
int calls[15];
double worst[15];
inline int bal(int x, int mod) {
    x %= mod;
    return x + ((x < -(mod / 2)) - (x > mod / 2)) * mod;
}
int exponent(int size) { return 32 - __builtin_clz(size - 1); }
long long checks = 0;
#ifndef EXACT
using U = uint64_t;
constexpr U prime = (U(1) << 61) - 1;
U pick() {
    U t;
    do {
        arc4random_buf(&t, sizeof(t));
        t &= prime;
    } while (t == prime);
    return t;
}
static inline U madd(U x, U y, U z) {
    __uint128_t a = __uint128_t(x) * y + z;
    U v = U(a >> 61) + (U(a) & prime);
    return v >= prime ? v - prime : v;
}
struct Hash {
    U x, y;
    Hash operator*(Hash b) const { return {madd(x, b.x, 0), madd(y, b.y, 0)}; }
};
Hash points{pick(), pick()}, step4 = points * points * points * points;
// Four Horner chains at x^4 in decreasing order of coefficient index.
// The chain at index N+1 mod 4 ends at degree 3.
template <typename F> Hash evaluate(int N, F f) {
    Hash t[4] = {};
    for (int j = N; j >= 0;) {
        for (int k = 0; k < 4; k++, j--)
            if (j >= 0) {
                long long a = f(j);
                U h = prime + U(a);
                t[k].x = madd(t[k].x, step4.x, h);
                t[k].y = madd(t[k].y, step4.y, h);
            }
    }
    Hash r{};
    for (int k = 0; k < 4; k++) {
        int i = (N % 4 + 1 + k) % 4;
        r.x = madd(r.x, points.x, t[i].x);
        r.y = madd(r.y, points.y, t[i].y);
    }
    return r;
}
void verify(Hash v, Hash w) {
    checks++;
    assert(v.x == w.x && v.y == w.y);
}
#endif
// Reduce nonnegative representatives with the Atlas exact packing routine.
P packed(P a, int d, int mod) {
    cap = d * (a.size() - 1) + 1;
    for (auto &v : a)
        if (int(v) < 0)
            v += mod;
    return power(a, d, mod);
}
struct Work {
#ifdef EXACT
    explicit Work(int) {}
#else
    vector<double> a, b;
    FFTSetupD setup;
    Work(int h) : a(1 << h), b(1 << h), setup(vDSP_create_fftsetupD(h, FFT_RADIX2)) {
        assert(setup);
    }
    ~Work() { vDSP_destroy_fftsetupD(setup); }
#endif
    // Compute p^3 at precision j+1. The top ghost only needs n slots.
    P next(const P &p, int j, bool last) {
        int N = 3 * (p.size() - 1), mod = p3[j + 1];
        P r(last ? m : N + 1);
        auto assign = [&](auto extract) {
            if (last) {
                for (int l = 1; l <= n; l++)
                    r[l] = extract(p3[l] + 2 * (m - l));
            } else
                for (int i = 0; i <= N; i++)
                    r[i] = extract(i);
        };
#ifndef EXACT
        if (j >= 8)
#endif
        {
            auto g = packed(p, 3, mod);
            assign([&](int t) { return bal(g[t], mod); });
        }
#ifndef EXACT
        else {
            int h = exponent(N + 1);
            calls[j]++;
            int L = 1 << h;
            DSPDoubleSplitComplex z{a.data(), a.data() + L / 2};
            fill_n(a.data(), L, 0);
            bool split = j >= 5;
            DSPDoubleSplitComplex other{b.data(), b.data() + L / 2};
            if (split)
                fill_n(b.data(), L, 0);
            for (int i = 0; i < int(p.size()); i++) {
                int v = int(p[i]), low = split ? bal(v, p3[(j + 1) / 2]) : v;
                (i % 2 ? z.imagp : z.realp)[i / 2] = low;
                if (split)
                    (i % 2 ? other.imagp : other.realp)[i / 2] = 3 * v - 2 * low;
            }
            if (split)
                vDSP_fft_zripD(setup, &other, 1, h, FFT_FORWARD);
            vDSP_fft_zripD(setup, &z, 1, h, FFT_FORWARD);
            if (split) {
                for (int i = 1; i < L / 2; i++) {
                    double x = z.realp[i], v = z.imagp[i], r = other.realp[i],
                           s = other.imagp[i];
                    z.realp[i] = (x * x - v * v) * r - 2 * x * v * s;
                    z.imagp[i] = (x * x - v * v) * s + 2 * x * v * r;
                }
                for (int i : {0, L / 2})
                    a[i] = a[i] * a[i] * b[i];
            } else {
                for (int i = 1; i < L / 2; i++) {
                    double x = z.realp[i], v = z.imagp[i];
                    z.realp[i] = x * (x * x - 3 * v * v);
                    z.imagp[i] = v * (3 * x * x - v * v);
                }
                for (int i : {0, L / 2})
                    a[i] = a[i] * a[i] * a[i];
            }
            vDSP_fft_zripD(setup, &z, 1, h, FFT_INVERSE);
            const double scale = 1. / (8 * L);
            auto val = [&](int i) -> long long {
                double x = (i % 2 ? z.imagp : z.realp)[i / 2] * scale;
                double v = nearbyint(x), err = fabs(x - v);
                assert(err < 0.04);
                worst[j] = max(worst[j], err);
                assert(fabs(v) < double(prime) / 4);
                return (long long)v;
            };
            auto hx = evaluate(p.size() - 1, [&](int i) {
                return split ? bal(int(p[i]), p3[(j + 1) / 2]) : int(p[i]);
            });
            auto hy =
                split ? evaluate(p.size() - 1,
                                 [&](int i) {
                                     return 3 * int(p[i]) - 2 * bal(int(p[i]), p3[(j + 1) / 2]);
                                 })
                      : hx;
            verify(hx * hx * hy, evaluate(N, val));
            assign([&](int i) {
                int r = val(i) % mod;
                assert((r - (i % 3 ? 0 : int(p[i / 3]))) % 3 == 0);
                return bal(r, mod);
            });
        }
#endif
        return r;
    }
    // C^2 through 2*deg(C), coefficients modulo 3.
    P square(const P &y) {
#ifdef EXACT
        return packed(y, 2, 3);
#else
        calls[0]++;
        int N = 2 * (y.size() - 1), h = exponent(N + 1), L = 1 << h;
        DSPDoubleSplitComplex z{a.data(), a.data() + L / 2};
        fill_n(a.data(), L, 0);
        for (int i = 0; i < int(y.size()); i++)
            (i % 2 ? z.imagp : z.realp)[i / 2] = int(y[i]);
        vDSP_fft_zripD(setup, &z, 1, h, FFT_FORWARD);
        for (int i = 1; i < L / 2; i++) {
            double x = z.realp[i], v = z.imagp[i];
            z.realp[i] = x * x - v * v;
            z.imagp[i] = 2 * x * v;
        }
        for (int i : {0, L / 2})
            a[i] *= a[i];
        vDSP_fft_zripD(setup, &z, 1, h, FFT_INVERSE);
        P out(N + 1);
        auto hx = evaluate(y.size() - 1, [&](int i) { return int(y[i]); });
        verify(hx * hx, evaluate(N, [&](int i) {
                   double x = (i % 2 ? z.imagp : z.realp)[i / 2] / (4 * L);
                   double v = nearbyint(x), err = fabs(x - v);
                   assert(err < 0.04);
                   worst[0] = max(worst[0], err);
                   assert(fabs(v) < 1e8);
                   out[i] = bal(int(v), 3);
                   return int(v);
               }));
        return out;
#endif
    }

    void end(const State &st) {
        const int N = p3[n - 1];
        const auto &A = st[0];
        P C = square(A);
        // mod 27, one extra digit to evaluate the ninth power cheaply
        P T = next(A, 2, false);
        P B(3 * N + 1), E(3 * N + 1);
        for (int i = 0; i <= 3 * N; i++) {
            int v = int(st[1][i]) - int(T[i]);
            assert(v % 3 == 0);
            B[i] = bal(v / 3, 3);
            E[i] = bal((int(T[i]) - (i % 3 ? 0 : int(A[i / 3]))) / 3, 3);
        }
        // X_(n-1)=0. Combine B^3 and the two terms of A^9 mod 27.
        P Z = next(B, 1, true);
        int outputs[15];
        for (int i = 1; i <= n; i++) {
            int h = p3[i] + 2 * (m - i);
            int v = int(st[2][i]) - (h % 3 ? 0 : int(T[h / 3])) - 3 * int(Z[i]);
            assert(v % 9 == 0);
            int val = v / 9;
            for (int l = h > 3 * N ? 1 : 0; l * 3 <= h; l++)
                val -= int(C[l]) * int(E[h - 3 * l]);
            outputs[i] = bal(val, 3);
        }
        // Restore the linear and quadratic terms in X_(n-1).
        B.resize(2 * N + 3);
        P G = square(B);
        B.resize(N + 3);
        for (int i = 0; i <= N + 2; i += 3)
            B[i] = bal(int(B[i]) + int(A[i / 3]), 3);
        P H = square(B);
        int u = 0, v = 0;
        for (int i = 0; i <= 2 * N; i++) {
            int e = 2 * N + 2 - i;
            u += int(C[i]) * (int(G[e]) - (e % 3 ? 0 : int(C[e / 3])));
        }
        for (int i = 0; i <= N; i++) {
            int e = N + 2 - i;
            v += int(A[i]) * (int(H[e]) + (e % 3 ? 0 : int(C[e / 3])));
        }
        for (int x = 0; x < 3; x++) {
            for (int i = 1; i <= n; i++) {
                int val = outputs[i];
                if (i == n - 1)
                    val += x;
                if (i == n)
                    val += x * u + x * x * v;
                putchar('0' + (val % 3 + 3) % 3);
            }
            putchar('\n');
        }
    }
};
void visit(Work &w, const State &st, int k, int word) {
    if (k == n - 1) {
        w.end(st);
        return;
    }
    for (int digit = 0; digit < 3; digit++) {
        int index = 3 * word + digit;
        int step = p3[n - k - 1];
        if (none_of(intervals.begin(), intervals.end(), [&](auto range) {
                return (index + 1) * step > range.first && index * step < range.second;
            }))
            continue;
        P a = st.front();
        assert(!a.back());
        a.back() = bal(digit, 3);
        State next;
        for (int j = 1; j < int(st.size()); j++) {
            bool last = k + j == m;
            a = w.next(a, j, last);
            P r(a.size());
            for (int i = 1; i < int(a.size()) - (!last); i++) {
                int diff = int(st[j][i]) - int(a[i]);
                assert(diff % 3 == 0);
                r[i] = bal(diff / 3, p3[j]);
            }
            next.push_back(std::move(r));
        }
        visit(w, next, k + 1, index);
    }
}
int main(int argc, char **argv) {
    assert(argc >= 4 && argc % 2 == 0);
    for (int i = 1; i < 18; i++)
        p3[i] = p3[i - 1] * 3;
    n = atoi(argv[1]);
    m = n + 1;
    assert(n >= 3 && n <= 12);
    for (int k = 2; k < argc; k += 2) {
        int first = atoi(argv[k]), limit = atoi(argv[k + 1]);
        assert(first >= 0 && first < limit && limit <= p3[n - 1]);
        assert(first % 3 == 0 && limit % 3 == 0);
        assert(intervals.empty() || intervals.back().second <= first);
        intervals.emplace_back(first, limit);
    }
    Work w(exponent(p3[m] + 1));
    State st;
    P a{1, 1};
    for (int i = 1; i <= m; i++) {
        a = w.next(a, i, i == m);
        P r(a.size());
        for (int j = 1; j < int(a.size()) - (i != m); j++) {
            assert(int(a[j]) % 3 == 0);
            r[j] = -int(a[j]) / 3;
        }
        st.push_back(std::move(r));
    }
    visit(w, st, 1, 0);
    fprintf(stderr, "%d", n);
    for (auto [first, limit] : intervals)
        fprintf(stderr, " %d %d", first, limit);
    for (int i = 0; i < 8; i++)
        fprintf(stderr, " %d %.9g", calls[i], worst[i]);
    fprintf(stderr, " checks %lld\n", checks);
}
