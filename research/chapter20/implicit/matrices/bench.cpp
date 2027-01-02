// Standalone C++17. N=81,243,729. All accumulators fit in uint16_t (4N < 65536).
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

using namespace std;
using Values = vector<uint16_t>;
using Row = vector<uint8_t>;

Row read_filter(int n) {
    vector<int> d(n), e(n);
    string label;
    cin >> label;
    assert(label == "-");
    for (int i = 0; i < n; ++i) cin >> d[i] >> e[i];
    int u, v;
    cin >> label;
    assert(label == "0");
    for (int i = 0; i < n; ++i) cin >> u >> v;
    cin >> label;
    assert(label == "1");
    Row f(n);
    for (int i = 0; i < n; ++i) {
        cin >> u >> v;
        assert(cin && d[i] > 0 && u > 0);
        f[i] = u * e[i] == d[i] * v;
    }
    return f;
}

Values kernel(const Row& f) {
    const int n = f.size();
    Values out(n*n);
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) out[i*n+j] = f[i*j % n];
    return out;
}

// Each layer stores inverses and the representative index of each ratio.
// The compact plan has no N by N arrays. q is the residual modulus N/d.
struct Plan {
    struct Layer {Values inverse, id;};
    struct Dot {uint16_t d, step, weight;};
    vector<Layer> layers;
    vector<Dot> reps;

    explicit Plan(int n) {
        for (int q = n; q; q /= 3) {
            Layer layer{Values(q), Values(q)};
            for (int t = 0; t < q; ++t) {
                int r = t;
                if (t % 3) {
                    int inv = t % 3;
                    // Hensel lifting, one extra trit per step.
                    for (int p = 3; p < q; p *= 3)
                        while ((inv*t) % (3*p) != 1) inv += p;
                    layer.inverse[t] = inv;
                    r = min(t, inv);
                }
                if (r == t) {
                    layer.id[t] = reps.size();
                    // Primitive ordered pairs with this ratio or its reciprocal.
                    int weight = q == 1 ? 1 : (2*q/3) * (t == 1 || t == q-1 ? 1 : 2);
                    reps.push_back({uint16_t(n/q), uint16_t((n/q)*t), uint16_t(weight)});
                } else layer.id[t] = layer.id[r];
            }
            layers.push_back(std::move(layer));
        }
    }

    uint16_t index(int a, int c) const {
        int j = 0;
        while ((a || c) && !(a % 3 || c % 3)) {a /= 3; c /= 3; ++j;}
        if (!a && !c) return layers.back().id[0];
        if (!(a % 3)) swap(a, c);
        const auto& layer = layers[j];
        return layer.id[c * layer.inverse[a] % layer.id.size()];
    }

    Values dense_plan(int n) const {
        Values table(n*n);
        for (int a = 0; a < n; ++a)
            for (int c = 0; c < n; ++c) table[a*n+c] = index(a,c);
        return table;
    }

    vector<int> histogram(int n, const Values& scores) const {
        vector<int> freq(n+1);
        for (size_t k = 0; k < reps.size(); ++k)
            freq[scores[k]] += reps[k].weight;
        return freq;
    }

    Values evaluate(const Row& f) const {
        const int n = f.size();
        Values out(reps.size());
        for (size_t k = 0; k < reps.size(); ++k) {
            int d = reps[k].d, step = reps[k].step;
            int s = 0;
            for (int i = 0, j = 0; i < n; i += d) {
                s += f[i] & f[j];
                j += step;
                if (j >= n) j -= n;
            }
            out[k] = d*s;
        }
        return out;
    }
};

Values expand(const Values& scores, const Values& table) {
    Values out(table.size());
    for (size_t i = 0; i < table.size(); ++i) out[i] = scores[table[i]];
    return out;
}

template<int N> struct Packed {
    static constexpr int words = (N+63)/64;
    vector<array<uint64_t,words>> bits;
    explicit Packed(const Row& f) : bits(N) {
        for (int i = 0; i < N; ++i)
            for (int j = 0; j < N; ++j)
                bits[i][j/64] |= uint64_t(f[i*j % N]) << (j%64);
    }

    Values square() const {
        Values out(N*N);
        for (int i = 0; i < N; ++i)
            for (int j = i; j < N; ++j) {
                int total = 0;
                for (int k = 0; k < words; ++k)
                    total += __builtin_popcountll(bits[i][k] & bits[j][k]);
                out[i*N+j] = out[j*N+i] = total;
            }
        return out;
    }
};

// L[a,j]=binom(a,j) mod 3. A step acts on columns (left) or rows (right).
void basis(Values& a, int n, bool to_pascal) {
    for (int step = 1; step < n; step *= 3) {
        auto triple = [&](int i, int stride, bool left) {
            int x = a[i], y = a[i+stride], z = a[i+2*stride];
            if (left) {
                // L^-1 on entry and L on exit
                a[i+stride] = (to_pascal ? y+3-x : x+y) % 3;
                a[i+2*stride] = (to_pascal ? x+y+z : x+3-y+z) % 3;
            } else {
                // L on entry and L^-1 on exit
                a[i] = (to_pascal ? x+y+z : x+3-y+z) % 3;
                a[i+stride] = (to_pascal ? y+3-z : y+z) % 3;
            }
        };
        for (int start = 0; start < n; start += 3*step)
            for (int j = start*n; j < (start+step)*n; ++j)
                triple(j, step*n, true);
        for (int start = 0; start < n*n; start += 3*step)
            for (int j = start; j < start+step; ++j)
                triple(j, step, false);
    }
}

Values triangular_square(const Values& t, int n) {
    Values out(n*n);
    for (int i = 0; i < n; ++i)
        for (int k = i-i%3; k < n; ++k) {
            int x = t[i*n+k];
            if (x)
                for (int j = k-k%3; j < n; ++j)
                    out[i*n+j] += x * t[k*n+j];
        }
    for (auto& x : out) x %= 3;
    return out;
}

// Median of 11 warmed measurements, each batched to at least 2 ms calibration.
// Keep the returned storage observable so the compiler cannot elide a result.
template<typename F> double time_us(F fn) {
    auto sample = [&](int iterations) {
        auto start = chrono::steady_clock::now();
        for (int i = 0; i < iterations; ++i) {
            auto result = fn();
            asm volatile("" : : "g"(&result) : "memory");
        }
        return chrono::duration<double, micro>(chrono::steady_clock::now()-start).count();
    };
    int batch = 1;
    while (sample(batch) < 2000) batch *= 2;
    array<double,11> data;
    for (auto& value : data) value = sample(batch)/batch;
    sort(data.begin(), data.end());
    return data[5];
}

template<int N> void run(const char* file) {
    const auto f = read_filter(N);
    const auto m = kernel(f);
    if (N == 81) {
        ifstream csv(file);
        char bit;
        for (auto x : m) {
            csv >> bit;
            if (bit == ',') csv >> bit;
            assert(csv && bit-'0' == x);
        }
    }

    Plan p(N);
    const auto lut = p.dense_plan(N);
    const auto scores = p.evaluate(f);
    const auto freq = p.histogram(N,scores);
    const auto dense = expand(scores,lut);
    vector<int> direct_freq(N+1);
    for (auto x : dense) ++direct_freq[x];
    assert(direct_freq == freq);
    assert(accumulate(freq.begin(),freq.end(),0) == N*N);
    const Packed<N> packed(f);
    assert(packed.square() == dense);
    auto t = m;
    basis(t,N,true);
    auto restored = t;
    basis(restored,N,false);
    assert(restored == m);
    auto result = triangular_square(t,N);
    basis(result,N,false);

    long long slots = 0, sum = 0, nnz = 0, active = 0, changed = 0;
    for (auto rep : p.reps) slots += N/rep.d;
    for (int i = 0; i < N; ++i) {
        long long row = 0, col = 0, raw = 0;
        for (int j = 0; j < N; ++j) {
            int h = i*N+j;
            if (i/3 > j/3) assert(!t[h]);
            row += t[h] != 0;
            col += t[j*N+i] != 0;
            raw += m[h] != 0;
            // Full conventional dot product, independent of ratio and compression.
            auto value = inner_product(m.begin()+i*N, m.begin()+(i+1)*N, m.begin()+j*N, 0);
            assert(value == dense[h] && value % 3 == result[h]);
            sum += value;
        }
        nnz += row;
        active += raw*raw;
        changed += row*col;
    }

    cout << "N=" << N << " ones_f=" << accumulate(f.begin(),f.end(),0)
         << " dots=" << p.reps.size() << " slots=" << slots
         << " total=" << sum << " nonzero=" << accumulate(m.begin(),m.end(),0)
         << " -> " << nnz << " summands=" << active << " -> " << changed << "\n";
    auto mode = max_element(freq.begin(),freq.end()) - freq.begin();
    cout << "  distinct scores " << count_if(freq.begin(),freq.end(),[](int x){return x>0;})
         << "   mode " << mode << "   frequency " << freq[mode] << "\n";
    cout << fixed << setprecision(2)
         << "  compact plan " << time_us([&]{return Plan(N);})
         << "   scores " << time_us([&]{return p.evaluate(f);})
         << "   both " << time_us([&]{return Plan(N).evaluate(f);})
         << "   histogram from scores " << time_us([&]{return p.histogram(N,scores);}) << "\n"
         << "  dense lookup plan " << time_us([&]{return p.dense_plan(N);})
         << "   expand " << time_us([&]{return expand(scores,lut);})
         << "   scores+expand " << time_us([&]{return expand(p.evaluate(f),lut);})
         << "   full setup+output " << time_us([&]{
                Plan plan(N);
                return expand(plan.evaluate(f),plan.dense_plan(N));
            }) << "\n"
         << "  pack " << time_us([&]{return Packed<N>(f);})
         << "   packed square " << time_us([&]{return packed.square();})
         << "   pack+square " << time_us([&]{return Packed<N>(f).square();})
         << "   with mod 3 " << time_us([&]{
                auto a = Packed<N>(f).square();
                for (auto& x : a) x %= 3;
                return a;
            }) << "\n"
         << "  Pascal setup " << time_us([&]{
                auto a = kernel(f);
                basis(a,N,true);
                return a;
            })
         << "   triangle " << time_us([&]{return triangular_square(t,N);})
         << "   triangle+decode " << time_us([&]{
                auto a = triangular_square(t,N);
                basis(a,N,false);
                return a;
            })
         << "   full setup+output " << time_us([&]{
                auto a = kernel(f);
                basis(a,N,true);
                auto b = triangular_square(a,N);
                basis(b,N,false);
                return b;
            }) << "\n";
}

int main(int argc, char** argv) {
    assert(argc == 3);
    cout << "median microseconds, " << __VERSION__ << "\n";
    string width = argv[1];
    if (width == "4") run<81>(argv[2]);
    else if (width == "5") run<243>(argv[2]);
    else if (width == "6") run<729>(argv[2]);
    else return 1;
}
