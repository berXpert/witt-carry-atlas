// Exact level-32 continued fractions in the Atlas order, with paired twists.
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

int edge[32][32];

int symbol(int a, int b) {
    int r=1, s=0, v=0;
    while (b) {
        int t=(r+((a/b)%32)*s)%32;
        v+=edge[t][s];
        r=s;
        s=t;
        a%=b;
        swap(a,b);
    }
    return v;
}

int main() {
    int table[48];
    for (int &v:table) if (!(cin>>v) || v>2 || v< -2) return 1;
    for (int c=0;c<32;c++) for (int d=0;d<32;d++) {
        if (!(c%2 || d%2)) continue;
        int inv=1;
        while (inv*(c%2?c:d)%32!=1) inv+=2;
        edge[c][d]=table[c%2?(d*inv)%32:32+(c*inv%32)/2];
    }
    int delta, n, size;
    if (!(cin>>delta>>n>>size) || delta<2 || delta>650000 || n<1 || n>5
        || size<1 || size>delta) return 1;
    vector<int> u(size), chi(size);
    for (int i=0;i<size;i++) {
        if (!(cin>>u[i]>>chi[i]) || u[i]<1 || u[i]>=delta ||
            (chi[i]!=1 && chi[i]!=-1)) return 1;
    }
    auto value=[&](int a,int b) {
        long long v=0;
        for (int i=0;i<size;i++)
            v+=chi[i]*symbol(a*delta+u[i]*b,b*delta);
        return v;
    };
    cout<<value(0,1)<<'\n';
    int m=1;
    for (int level=0;level<=n;level++,m*=3) {
        int a=1, b=m*3;
        for (int j=0;j<m;j++,a=4*a%b) cout<<value(a,b)<<' ';
        cout<<'\n';
    }
}
