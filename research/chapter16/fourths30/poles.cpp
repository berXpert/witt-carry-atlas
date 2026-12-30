// Independent check on the complete selected ghost output, in input order.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std;
using Series = vector<int>;

Series product(const Series& a, const Series& b, int n) {
    Series c(n);
    for (int i=0;i<n && i<int(a.size());++i)
        if (a[i])
            for (int j=0;j<n-i && j<int(b.size());++j)
                c[i+j]+=a[i]*b[j];
    for (int& v:c) v%=3;
    return c;
}

Series cube(const Series& a, int n) {
    Series c(n);
    for (int i=0;3*i<n && i<int(a.size());++i) c[3*i]=a[i];
    return c;
}

// The unit series r with f*r^2=1 satisfies r=f*r^3.
Series inverse_root(const Series& f, int n) {
    assert(f[0]==1 && int(f.size())>=n);
    Series r(n);
    r[0]=1;
    for (int i=1;i<n;i++) {
        for (int j=0;3*j<=i;j++) r[i]+=f[i-3*j]*r[j];
        r[i]%=3;
    }
    return r;
}

int obstruction(const Series& s, const Series& x, const Series& y) {
    int k=s.size();
    // Residual indexed by pole, principal parts by offset from leading term.
    Series z(k+1);
    for (int i=0;i<k;++i) z[k-i]=(s[i]+3-y[i])%3;
    for (int round=1;round<=3;++round) {
        z=cube(z,3*k+1);
        for (auto row:{&x,&y}) {
            int n=row->size(),c=z[n];
            for (int i=0;i<n;++i) z[n-i]=(z[n-i]+(3-c)*(*row)[i])%3;
        }
        // Future rows have poles at most 2k/3 in this scale.
        for (int i=2*k/3+1;i<=3*k;++i)
            if (z[i]) return round;
    }
    return 0;
}

int main() {
    string a,b;
    int count[4]={},total=0;
    while (cin>>a) {
        assert(cin>>b);
        assert(a.size()==b.size() && a.size()%12==0);
        int k=a.size()/12;
        assert(0<k && k<=972);
        assert(a.find_first_not_of("012")==string::npos && b.find_first_not_of("012")==string::npos);
        assert(a.find_first_not_of('0')==4*k && b.find_first_not_of('0')==8*k);
        Series m(4*k),d(4*k);
        for (int i=0;i<4*k;++i) {
            m[i]=a[4*k+i]-'0';
            d[i]=b[8*k+i]-'0';
        }
        auto square=product(m,m,4*k);
        int tau=d[0],alpha=m[0];
        for (int i=0;i<4*k;++i) {
            d[i]=(d[i]+(3-tau)*square[i])%3;
            if (i<k) assert(d[i]==0);
            m[i]=m[i]*alpha%3;
        }
        d.erase(d.begin(),d.begin()+k);
        int beta=d[0];
        assert(beta);
        for (int& v:d) v=v*beta%3;
        auto x=inverse_root(m,2*k);
        auto s=inverse_root(product(x,m,k),k);
        assert(product(s,s,k)==Series(x.begin(),x.begin()+k));
        auto y=product(product(cube(x,k),product(x,x,k),k),d,k);
        count[obstruction(s,x,y)]++;
        ++total;
    }
    assert(total==5792 && !count[0]);
    cout<<"obstruction rounds 1 2 3: "<<count[1]<<" "<<count[2]<<" "<<count[3]<<"\n";
}
