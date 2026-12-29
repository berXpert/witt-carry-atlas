// Direct forward enumeration in F3[T]. No join or decoder calls.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif

// Coefficients are disjoint bit sets of positive and negative positions.
struct Poly {
    uint32_t pos, neg;
    Poly times(int a) const {
        return a == 1 ? *this : a == 2 ? Poly{neg,pos} : Poly{0,0};
    }
    Poly shift() const { return {pos << 1, neg << 1}; }
    Poly operator+(Poly b) const {
        auto az = ~(pos | neg), bz = ~(b.pos | b.neg);
        return {(az & b.pos) | (bz & pos) | (neg & b.neg),
                (az & b.neg) | (bz & neg) | (pos & b.pos)};
    }
};

struct Column {
    Poly X, Y;
    int x, s;
    Column step(int p, int q) const {
        int z = (s+3-p)%3, c = p*x%3, e = q*z%3;
        return {X.shift()+X.times(c*(1+e)%3)+Y.times(e),
                (X.times(c)+Y).shift(), x, z};
    }
    Poly contact() const {
        return (X.times(s)+Y.times(x)).shift()+Y.times(s)+X.times(3-x);
    }
    bool silent() const {
        if (!s) return false;
        auto r = contact();
        return !(r.pos | r.neg);
    }
};

Column parent(const string& w) {
    int s = w[0]-'0', x = 3-s;
    Poly a = Poly{1,0}.times(x);
    Column v{a, a, x, s};
    for (int i=1; i<13; i+=2) v = v.step(w[i]-'0', w[i+1]-'0');
    assert(v.silent() && v.s == x);
    return v;
}

string word(28, '0');
array<array<unsigned,2>,15> countBySign{};
unsigned traces = 0, tests = 0;
uint64_t visited = 0;

// A companion column (0,x) evaluates to g(T)(1+T) on a return.
// Thus the first occupied bit gives k and its sign gives the multiplier.
pair<int,int> leading(int x) {
    Column v{{0,0}, Poly{1,0}.times(x), x, x};
    for (int i=0; i<28; i+=2) v = v.step(word[i]-'0', word[i+1]-'0');
    auto c = v.contact();
    assert(c.pos | c.neg);
    int k = __builtin_ctz(c.pos | c.neg);
    return {k, (c.pos >> k & 1) ? 1 : 2};
}

void visit(int n, Column a, Column b, int seen, int firstStop) {
    for (int p=1; p<=2; ++p) for (int q=1; q<=2; ++q) {
        word[2*n-2] = '0'+p;
        word[2*n-1] = '0'+q;
        auto u = a.step(p,q), v = b.step(p,q);
        int first = u.silent(), second = v.silent();
        ++visited;
        countBySign[n][0] += first;
        countBySign[n][1] += second;
        int now = seen | first | (second<<1);
        if (n<=10 && now==3) {
            assert(n==10 && seen!=3 && !(first && second));
            ++traces;
            cout << "trace " << word.substr(0,20) << " earlier sign " << seen << " at " << firstStop << '\n';
        }
        if (first && second) {
            assert(n==14);
            auto [k,i] = leading(1);
            auto [l,j] = leading(2);
            assert(k!=l);
            ++tests;
            cout << "final " << word << " (k,unit) " << k << ' ' << i
                 << " / " << l << ' ' << j << '\n';
        }
        if (n<14) visit(n+1,u,v,now,firstStop ? firstStop : (now ? n : 0));
    }
}

int main() {
    auto a = parent("2122221212111"), b = parent("1211111121222");
    assert(a.x==1 && b.x==2);
    // K11 proves equal silence within each sign (same primitive column).
    visit(1,a,b,0,0);
    assert(visited==357913940 && traces==4 && tests==6);
    cout << "visited " << visited << "\nreturns per sign";
    for (int i=1; i<=14; ++i) {
        assert(countBySign[i][0]==countBySign[i][1]);
        cout << ' ' << countBySign[i][0];
    }
    cout << '\n';
}
