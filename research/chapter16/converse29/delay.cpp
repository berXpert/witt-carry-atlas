// Every vector below is relative to its leading weight in units of m.
#define main ancestry_entry
#include "../ancestry/scan.cpp"
#undef main
#include <map>
#include <string>

// Compute A(y)^27 from the prefix y in the short case at z.
map<int,P> corrections;
const P& correction(int word, int m) {
    if (corrections.count(word)) return corrections.at(word);
    assert(m%6==0);
    cap=(6*m+26)/27;
    State s;
    P y{1,1};
    for (int i=1; i<=n-2; ++i) {
        int mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for (int j=1; j<min(cap,p3[i]); ++j) {
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        s.push_back(std::move(f));
    }
    for (int i=n-4; i>=0; --i) s=child(s,word/p3[i]%3);
    assert(ord(s[0])==m/6);
    P r(3*m);
    for (int j=m/6; j<cap; ++j) r[27*j-3*m]=s[0][j]%3;
    return corrections.emplace(word,std::move(r)).first->second;
}

P frobenius(const P& a, int n) {
    P u(n);
    for (int i=0; 3*i<n; ++i) u[3*i]=a[i];
    return u;
}

P mul(const P& a, const P& b, int n) {
    P u(n);
    for (int i=0; i<n && i<int(a.size()); ++i) if (a[i])
        for (int j=0; i+j<n && j<int(b.size()); ++j) u[i+j]+=a[i]*b[j];
    for (auto& t:u) t%=3;
    return u;
}

void add(P& a, const P& b, int c, int shift=0) {
    for (size_t j=0; j+shift<a.size() && j<b.size(); ++j)
        a[j+shift]=(a[j+shift]+c*b[j])%3;
}

int main(int argc, char** argv) {
    assert(argc==2);
    n=stoi(argv[1]);
    assert(n==12 || n==13);
    for (int j=1; j<18; ++j) p3[j]=3*p3[j-1];
    string line, A, B;
    getline(cin,line); // atlas summary
    getline(cin,line); // number selected
    int i,m,h,total=0,branches=0;
    int maxExtra=0,base=1,index=0;
    while (cin >> i >> m >> h >> A >> B) {
        assert(i%3 && i/3%3 && h>=2*m && h<4*m);
        assert(int(A.size())>=3*m && int(B.size())>=4*m-h);
        P M(2*m),H(2*m);
        for (int j=0; j<2*m; ++j) M[j]=A[j]-'0';
        for (int j=h-2*m; j<2*m; ++j) H[j]=B[j+2*m-h]-'0';
        P M2=mul(M,M,2*m), M3=frobenius(M,3*m);
        P M4=mul(M,M3,2*m),M5=mul(M,M4,m);
        P start=M3;
        if (i/9%3 && !(i/27%3)) add(start,correction(i/27,m),1);
        add(start,M5,1,2*m);
        for (int a:{1,2}) {
            P X=H;
            add(X,M2,3-a);
            int c=X[0];
            if (!c) continue;
            P X2=mul(X,X,2*m), X3=frobenius(X,3*m), X4=mul(X,X3,m);
            for (int b:{1,2}) {
                P S=start;
                add(S,M4,a,m);
                add(S,X2,3-b,m);
                P E=X3;
                add(E,X4,b,2*m);
                add(E,mul(S,S,3*m),3-c);
                int j=find_if(E.begin(),E.end(),[](unsigned v){return v!=0;})-E.begin();
                assert(!E[0] && j>0 && j<3*m);
                if (j*base>maxExtra*m) {
                    cerr << n << ' ' << i << ' ' << a << ' ' << b << ' ' << c
                         << ' ' << 6*m+j << '\n';
                    maxExtra=j;
                    base=m;
                    index=i;
                }
                ++branches;
            }
        }
        ++total;
    }
    assert(cin.eof() && total==(n==12 ? 47322 : 163558));
    cout << "length " << n+2 << " ordinary prefixes " << total << " weighted branches " << branches << '\n';
    cout << "largest delayed order / depth at z " << 6*base+maxExtra << "/" << base
         << " prefix index " << index << '\n';
}
