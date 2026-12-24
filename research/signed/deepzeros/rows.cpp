// Compute level-32 symbols of all translated cusps, in units of 1/4.
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

int manin[48], slot[32][32];

int symbol(int a, int b) {
    int r = 1, s = 0, value = 0;
    while (b) {
        int t = (r + (a/b % 32)*s) % 32;
        value += manin[slot[t][s]];
        r = s;
        s = t;
        int rem = a%b;
        a = b;
        b = rem;
    }
    return value;
}

int main() {
    for (int& v : manin) if (!(cin >> v) || v < -2 || v > 2) return 1;
    for (int c=0; c<32; ++c) for (int d=0; d<32; ++d) if ((c|d)&1) {
        int u = 1;
        while (((c&1 ? c : d)*u)%32 != 1) u += 2;
        slot[c][d] = c&1 ? d*u%32 : 32 + (c*u%32)/2;
    }
    int delta, count;
    if (!(cin >> delta >> count) || (delta != 1745 && delta != 7432)) return 1;
    if (count <= 0 || count > delta) return 1;
    vector<int> shift(count), weight(count);
    for (int i=0; i<count; i++) {
        if (!(cin >> shift[i] >> weight[i])) return 1;
        if (shift[i]<=0 || shift[i]>=delta || (weight[i]!=1 && weight[i]!=-1)) return 1;
    }
    for (int n=1, b=9; n<=(delta==1745 ? 6 : 8); ++n, b*=3) {
        int a = 1;
        for (int j=0; j<b/3; ++j) {
            int v = 0;
            for (int i=0; i<count; ++i)
                v += weight[i] * symbol(a*delta + b*shift[i], b*delta);
            cout << v << ' ';
            a = 4*a % b;
        }
        assert(a==1);
        cout << '\n';
    }
}
