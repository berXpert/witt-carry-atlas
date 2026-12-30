// Partial final probes. Build core28.h as in README.
#include "core28.h"
bool baseline, scalar;
int slot(int i) { return p3[i] + 2 * (m - i); }

P cube(Work &w, const P &p, int j) {
    // Keep the coefficient bound needed for dual evaluation checks.
    if (j >= 7 && p.size() > 531442) {
        auto g = packed(p, 3, p3[j + 1]);
        for (auto &a : g)
            a = bal(a, p3[j + 1]);
        return g;
    }
    return w.next(p, j, false);
}

P capcube(Work &w, const P &a, int j, int h) {
    return cube(w, P(a.begin(), a.begin() + h + 1), j);
}

// y is the original row, a=y^q modulo 3*q. For h prime to 3,
// compute [z^h] y^(3q)/(3q) over F3 using q=3^(j-1).
int highest(int h, int q, const P &a, const P &square) {
    assert(h % 3 != 0);
    int sum = 0;
    for (int l = h / q; l >= 0; l--) {
        int i = h - l * q;
        if (i >= int(a.size()))
            continue;
        long long b = 1LL * i * int(a[i]);
        assert(b % q == 0);
        sum += int(b / q % 3) * int(square[l]);
    }
    return bal((h % 3) * sum, 3);
}

// Top row. Lower slots are exact residuals. The last two retain
// just the terms that see a required active digit.
P finish_row(Work &w, const P &old, const P &y, const P &a, int j) {
    P r(m);
    if (baseline) {
        P low = capcube(w, a, j, slot(n - 2));
        for (int i = 1; i <= n - 2; i++) {
            int v = int(old[i]) - int(low[slot(i)]);
            assert(v % 3 == 0);
            r[i] = bal(v / 3, p3[j]);
        }
    }
    if (j <= 4 && (scalar || (baseline && j == 3))) {
        auto C = w.square(y);
#ifdef CROSS_TOP
        // The direct cubic uses an extra trit before division.
        auto direct = w.next(a, j, true);
#endif
        for (int i = n - 1; i <= n; i++) {
            if (i == n - 1 && !(baseline && j == 3))
                continue;
            if (i == n && !scalar)
                continue;
            int term = highest(slot(i), p3[j - 1], a, C);
#ifdef CROSS_TOP
            assert(int(direct[i]) % p3[j] == 0);
            assert(bal(int(direct[i]) / p3[j], 3) == term);
#endif
            r[i] = bal(int(old[i]) - term, 3);
        }
    }
    return r;
}

void output(Work &w, const State &st) {
    int N = p3[n - 1];
    const auto &A = st[0];
    P T = cube(w, A, 2);
    P C = w.square(A);
    int bound = scalar ? 3 * N : slot(n - 1);
    P B(bound + 1), E(bound + 1);
    for (int i = 0; i <= bound; i++) {
        int v = int(st[1][i]) - int(T[i]);
        assert(v % 3 == 0);
        B[i] = bal(v / 3, 3);
        E[i] = bal((int(T[i]) - (i % 3 ? 0 : int(A[i / 3]))) / 3, 3);
    }
    // Interpolate the last input before X_n with one set of products.
    int outputs[15] = {};
    P G = w.square(B);
    P Z;
    if (baseline)
        Z = capcube(w, B, 1, slot(n - 2));
    for (int i = baseline ? 1 : n; i <= (scalar ? n : n - 1); i++) {
        int h = slot(i);
        int val = int(st[2][i]);
        if (i <= n - 2) {
            val -= (h % 3 ? 0 : int(T[h / 3])) + 3 * int(Z[h]);
            assert(val % 9 == 0);
            val /= 9;
        } else {
            int sum = 0;
            for (int k = 1; k <= min(h, bound); k++)
                sum += (k % 3) * int(B[k]) * int(G[h - k]);
            val -= (h % 3) * sum;
        }
        for (int l = h > bound ? 1 : 0; 3 * l <= h; l++)
            val -= int(C[l]) * int(E[h - 3 * l]);
        outputs[i] = bal(val, 3);
    }
    if (baseline) {
        for (int i = 1; i < n; i++)
            putchar('0' + (outputs[i] + 3) % 3);
    }
    if (scalar) {
        B.resize(N + 3);
        for (int i = 0; i <= N + 2; i += 3)
            B[i] = bal(int(B[i]) + int(A[i / 3]), 3);
        P H = w.square(B);
        int u = 0, v = 0;
        for (int i = 0; i <= 2 * N; i++) {
            int e = 2 * N + 2 - i;
            u += int(C[i]) * (int(G[e]) - (e % 3 ? 0 : int(C[e / 3])));
        }
        for (int i = 0; i <= N; i++) {
            int e = N + 2 - i;
            v += int(A[i]) * (int(H[e]) + (e % 3 ? 0 : int(C[e / 3])));
        }
        for (int x = 0; x < 3; x++)
            putchar('0' + ((outputs[n] + x * u + x * x * v) % 3 + 3) % 3);
    }
    putchar('\n');
}

void scan(Work &w, const State &st, int k, int word) {
    if (k == n - 1) {
        output(w, st);
        return;
    }
    for (int digit = 0; digit < 3; digit++) {
        int index = 3 * word + digit, step = p3[n - k - 1];
        if (none_of(intervals.begin(), intervals.end(), [&](auto range) {
                return (index + 1) * step > range.first && index * step < range.second;
            }))
            continue;
        P y = st.front();
        assert(!y.back());
        y.back() = bal(digit, 3);
        P a = y;
        State next;
        for (int j = 1; j < int(st.size()); j++) {
            if (k + j == m) {
                next.push_back(finish_row(w, st[j], y, a, j));
                break;
            }
            a = cube(w, a, j);
            P r(a.size());
            for (int i = 1; i < int(a.size()) - 1; i++) {
                int diff = int(st[j][i]) - int(a[i]);
                assert(diff % 3 == 0);
                r[i] = bal(diff / 3, p3[j]);
            }
            next.push_back(std::move(r));
        }
        scan(w, next, k + 1, index);
    }
}
int main(int argc, char **argv) {
    assert(argc >= 5 && argc % 2);
    for (int i = 1; i < 18; i++)
        p3[i] = p3[i - 1] * 3;
    n = atoi(argv[1]);
    m = n + 1;
    assert(1 <= atoi(argv[2]) && atoi(argv[2]) <= 3);
    baseline = atoi(argv[2]) & 1;
    scalar = atoi(argv[2]) & 2;
    assert(n >= 6 && n <= 14 && (baseline || scalar));
    for (int k = 3; k < argc; k += 2) {
        int first = atoi(argv[k]), limit = atoi(argv[k + 1]);
        assert(first >= 0 && first < limit && limit <= p3[n - 1]);
        assert(first % 3 == 0 && limit % 3 == 0);
        assert(intervals.empty() || intervals.back().second <= first);
        intervals.emplace_back(first, limit);
    }
    Work w(exponent(p3[m] + 1));
    State st;
    P a{1, 1};
    for (int i = 1; i <= n; i++) {
        a = cube(w, a, i);
        P r(a.size());
        for (int j = 1; j < int(a.size()) - 1; j++) {
            assert(int(a[j]) % 3 == 0);
            r[j] = -int(a[j]) / 3;
        }
        st.push_back(std::move(r));
    }
    P initial(m);
    if (baseline) {
        P g = capcube(w, a, m, slot(n - 2));
        for (int i = 1; i <= n - 2; i++) {
            assert(int(g[slot(i)]) % 3 == 0);
            initial[i] = -int(g[slot(i)]) / 3;
        }
    }
    st.push_back(std::move(initial));
    scan(w, st, 1, 0);
    fprintf(stderr, "%d", n);
    for (auto [first, limit] : intervals)
        fprintf(stderr, " %d %d", first, limit);
    for (int i = 0; i < 8; i++)
        fprintf(stderr, " %d %.9g", calls[i], worst[i]);
    fprintf(stderr, " checks %lld\n", checks);
}
