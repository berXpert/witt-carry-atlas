// Input from linear.py. Restrict to the first 15 basis vectors.
#include <array>
#include <iostream>
#include <vector>
using namespace std;

constexpr int dim = 15;
constexpr unsigned all = (1u<<27)-1;
long long visits[dim+1];
int plus3[27][27], negative[27], value[dim][3];
struct Rule {
    int n = 0;
    const int *term[dim]{};
};
vector<Rule> rules[dim];

bool extend(int k) {
    ++visits[k];
    if (k==dim) return true;
    unsigned used = 0;
    for (const auto &r : rules[k]) {
        int a = 0;
        for (int j=0; j<r.n; ++j) a = plus3[a][*r.term[j]];
        used |= 1u<<a;
        if (used==all) return false;
    }
    for (unsigned opts=all^used; opts; opts&=opts-1) {
        int a = __builtin_ctz(opts);
        value[k][1] = a;
        value[k][2] = negative[a];
        if (extend(k+1)) return true;
    }
    return false;
}

int main() {
    for (int i=0; i<27; ++i)
        for (int j=0; j<27; ++j)
            for (int t=1; t<=9; t*=3) plus3[i][j] += (i/t+j/t)%3*t;
    for (int i=0; i<27; ++i) negative[i] = plus3[i][i];
    int count = 0;
    for (int i=0; i<3648; ++i) {
        array<int,23> d;
        int k = -1;
        for (int j=0; j<23; ++j) {
            if (!(cin>>d[j]) || d[j]<0 || d[j]>2) return 2;
            if (d[j]) k = j;
        }
        if (k<0) return 2;
        if (k>=dim) continue;
        ++count;
        Rule r;
        // Solve sum d_j L_j = 0 for the last unknown L_k.
        for (int j=0; j<k; ++j)
            if (d[j]) r.term[r.n++] = &value[j][3-d[j]*d[k]%3];
        rules[k].push_back(r);
    }
    // linear.py checks that the first three span 13 forbidden directions.
    for (int j=0,t=1; j<3; ++j,t*=3) {
        value[j][1] = t;
        value[j][2] = negative[t];
    }
    cout<<"directions "<<count<<endl;
    if (extend(3)) return 1;
    for (int k=3; k<=dim; ++k) cout<<k<<" "<<visits[k]<<'\n';
}
