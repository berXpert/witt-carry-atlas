// Use the established integer ghosts at selected leaves only.
#define main ancestry_entry
#include "../ancestry/scan.cpp"
#undef main

vector<int> leaves;

void walk(const State& s, int left, size_t first, size_t last) {
    if (!left) {
        assert(first+1 == last);
        P b = child(s,0)[0];
        for (int k=0; k<cap; ++k) b[k] = (b[k]+3-s[0][k]%3)%3;
        int d=ord(s[0]), h=ord(b);
        assert(d && h);
        cout << leaves[first] << ' ' << d << ' ' << h << ' ';
        for (int k=d; k<cap; ++k) cout << s[0][k]%3;
        cout << ' ';
        for (int k=h; k<cap; ++k) cout << b[k];
        cout << '\n';
        return;
    }
    for (size_t i=first; i<last;) {
        int w=leaves[i]/p3[left-1];
        size_t j=i+1;
        while (j<last && leaves[j]/p3[left-1]==w) ++j;
        walk(child(s,w%3),left-1,i,j);
        i=j;
    }
}

int main() {
    for (int j=1; j<18; ++j) p3[j]=3*p3[j-1];
    int count;
    while (cin >> n >> cap >> count) {
        assert(1<=n && n<=13 && 2<=cap && cap<=16384 && count>0);
        leaves.resize(count);
        for (int j=0; j<count; ++j) {
            cin >> leaves[j];
            assert(cin && leaves[j]>=0 && leaves[j]<p3[n] && (!j || leaves[j-1]<leaves[j]));
        }
        State s;
        P y{1,1};
        for (int i=1; i<=n+2; ++i) {
            int mod=p3[i+1];
            y=power(y,3,mod);
            P f(cap);
            for (int j=1; j<min(cap,p3[i]); ++j) {
                assert(y[j]%3==0);
                f[j]=(mod-y[j])%mod/3;
            }
            s.push_back(std::move(f));
        }
        walk(s,n,0,leaves.size());
        cout.flush();
    }
}
