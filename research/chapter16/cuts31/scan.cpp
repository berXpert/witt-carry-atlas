// Complete final probes on blocks of nine words. Adapted from signed29/scan.cpp.
// Build the unmodified header core28.h as in the README.
#include "work.h"
int digit_before_pair;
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

// Lower slots use integral residuals. Derivatives at the last two slots
// give all contributions, with no shifts left to restore.
P finish_row(Work &w, const P &old, const P &y, const P &a, int j) {
    P r(m);
    if (!digit_before_pair) {
        P low = capcube(w, a, j, slot(n - 2));
        for (int i = 1; i <= n - 2; i++) {
            int v = int(old[i]) - int(low[slot(i)]);
            assert(v % 3 == 0);
            r[i] = bal(v / 3, p3[j]);
        }
    }
    auto C = w.square(y);
    for (int i = n - 1; i <= n; i++) {
        int term = highest(slot(i), p3[j - 1], a, C);
        r[i] = bal(int(old[i]) - term, 3);
    }
    return r;
}

void output(Work &w, const State &st) {
    int N = p3[n - 1];
    const auto &A = st[0];
    P T = cube(w, A, 2);
    P C = w.square(A);
    int bound = 3 * N;
    P B(bound + 1), E(bound + 1);
    for (int i = 0; i <= bound; i++) {
        int v = int(st[1][i]) - int(T[i]);
        assert(v % 3 == 0);
        B[i] = bal(v / 3, 3);
        E[i] = bal((int(T[i]) - (i % 3 ? 0 : int(A[i / 3]))) / 3, 3);
    }
    // Interpolate the last input before X_n with one set of products.
    int outputs[15] = {};
    int L = 1 << exponent(2*N+2);
    while (L > 2*N+2) L /= 2;
    assert(L <= 2*N+2 && 2*L > 3*N+3);
    // B = B0 + z^L Bh. Only terms linear in Bh can contribute.
    P G = w.square(P(B.begin(), B.begin()+L));
    P Z;
    if (!digit_before_pair)
        Z = capcube(w, B, 1, slot(n - 2));
    for (int i = digit_before_pair ? n-1 : 1; i <= n; i++) {
        int h = slot(i);
        int val = int(st[2][i]);
        if (i <= n - 2) {
            val -= (h % 3 ? 0 : int(T[h / 3])) + 3 * int(Z[h]);
            assert(val % 9 == 0);
            val /= 9;
        } else {
            int sum = 0;
            for (int k = 1; k <= min(h, L-1); k++)
                sum += (k % 3) * int(B[k]) * int(G[h - k]);
            val -= (h % 3) * sum;
            for (int k = L; k <= min(h, bound); k++)
                val -= int(B[k])*int(G[h-k]);
        }
        for (int l = h > bound ? 1 : 0; 3 * l <= h; l++)
            val -= int(C[l]) * int(E[h - 3 * l]);
        outputs[i] = bal(val, 3);
    }
    {
        // X_(n-2) has slope -1 and leaves the earlier readings fixed.
        static int previous[15];
        for (int i = 1; i <= n-2; i++) {
            if (digit_before_pair)
                outputs[i] = bal(previous[i] - (i == n-2 ? digit_before_pair : 0), 3);
            else
                previous[i] = outputs[i];
        }
        for (int i = 1; i < n; i++)
            putchar('0' + (outputs[i] + 3) % 3);
    }
    {
        // Only a short correction to B0^2 is needed for the linear reading.
        int r = 2*N+2-L;
        P d(B.begin()+L, B.begin()+L+r+1);
        auto d2 = w.square(d);
        for (int i = 0; i <= r; i++)
            d[i] = bal(int(B[i]) + int(d[i]), 3);
        auto total = w.square(d);
        for (int i = 0; i <= r; i++)
            G[L+i] = bal(int(G[L+i]) + int(total[i]) - int(d2[i]) - int(G[i]), 3);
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
        digit_before_pair = k == n-2 ? digit : 0;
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
    assert(atoi(argv[2]) == 3);  // Same mode number as signed29
    assert(n == 13 || n == 8 || n == 10);
    for (int k = 3; k < argc; k += 2) {
        int first = atoi(argv[k]), limit = atoi(argv[k + 1]);
        assert(first >= 0 && first < limit && limit <= p3[n - 1]);
        assert(first % 9 == 0 && limit % 9 == 0);
        assert(intervals.empty() || intervals.back().second <= first);
        intervals.emplace_back(first, limit);
    }
    Work w(exponent(p3[n] + 1));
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
    {
        P g = capcube(w, a, m, slot(n - 2));
        for (int i = 1; i <= n - 2; i++) {
            assert(int(g[slot(i)]) % 3 == 0);
            initial[i] = -int(g[slot(i)]) / 3;
        }
    }
    // The all-head terms are -h^(-1) for these odd slots.
    initial[n-1] = bal(-(slot(n-1)%3), 3);
    initial[n] = bal(-(slot(n)%3), 3);
    st.push_back(std::move(initial));
    scan(w, st, 1, 0);
    fprintf(stderr, "%d", n);
    for (auto [first, limit] : intervals)
        fprintf(stderr, " %d %d", first, limit);
    for (int i = 0; i < 8; i++)
        fprintf(stderr, " %d %.9g", calls[i], worst[i]);
    fprintf(stderr, " checks %lld\n", checks);
}
