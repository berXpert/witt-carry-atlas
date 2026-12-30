// Use the length-13 prefix twice. Arrays for the ordinary test have
// their leading weights removed, with a further m coefficients retained.
#define main ancestry_main
#include "../ancestry/scan.cpp"
#undef main
#include <map>
#include <string>

P mul(const P& a, const P& b, int len) {
    P result(len);
    for (int i=0; i<len && i<int(a.size()); ++i) if (a[i])
        for (int j=0; j+i<len && j<int(b.size()); ++j)
            result[i+j]+=a[i]*b[j];
    for (auto& x:result) x%=3;
    return result;
}

void add(P& a, const P& b, unsigned c, int shift=0) {
    assert(shift>=0);
    for (size_t j=0; j<b.size() && j+shift<a.size(); ++j)
        a[j+shift]=(a[j+shift]+c*b[j])%3;
}

P cube(const P& a,int len) {
    P result(len);
    for (int j=0; 3*j<len && j<int(a.size()); ++j) result[3*j]=a[j];
    return result;
}

int first(const P& p) {
    return find_if(p.begin(),p.end(),[](unsigned x){return x!=0;})-p.begin();
}

// For z ending in exactly three units compute A(y)^27 below 5m.
// The prefix y has eleven digits. Store A(y) once per y.
map<int,P> saved;
P correction(int y,int m) {
    assert(m%6==0);
    cap=(5*m+26)/27;
    if (!saved.count(y)) {
        State state;
        P f{1,1};
        for (int i=1; i<=12; ++i) {
            int mod=p3[i+1];
            f=power(f,3,mod);
            P g(cap);
            for (int j=1; j<min(cap,p3[i]); ++j) {
                assert(f[j]%3==0);
                g[j]=(mod-f[j])%mod/3;
            }
            state.push_back(std::move(g));
        }
        for (int i=10; i>=0; --i) state=child(state,y/p3[i]%3);
        saved.emplace(y,std::move(state[0]));
    }
    const P& a=saved.at(y);
    assert(int(a.size())==cap && ord(a)==m/6);
    P r(m);
    for (int j=m/6; j<cap; ++j) r[27*j-4*m]=a[j]%3;
    return r;
}

struct Peak {
    int num=0,den=1,index=0;
    void update(int a,int b,int i) {
        if (a*den>num*b) {num=a;den=b;index=i;}
    }
    void print() const {cout<<num<<"/"<<den<<" at index "<<index<<'\n';}
};

int regular=0,third=0,halfway=0,branches=0,raised=0;
int byResonance[2][2]{};
Peak delayed;
void ordinary(int i,int x,int m,const P& A,const P& B) {
    assert(2*m==3*x || 7*m==9*x || 5*m==6*x);
    assert(int(A.size())>=2*m-x && int(B.size())>=m);
    P A2=mul(A,A,2*m-2*x), A3=cube(A,3*m-3*x);
    P A4=mul(A,A3,max(0,3*m-4*x));
    for (int q:{1,2}) {
        int z=3*i+q;
        P M(B.begin(),B.begin()+m);
        add(M,A2,3-q,2*x-m);
        P H(m);
        add(H,A3,1,3*x-2*m);
        add(H,A4,q,4*x-2*m);
        int tau=H[0];
        assert(M[0] && bool(tau)==(2*m==3*x));
        P M2=mul(M,M,m), J=H;
        add(J,M2,3-tau);
        int j=first(J);
        bool opening=i/3%3 && !(i/9%3);
        assert(j>0 && (j<m || opening));
        if (3*j!=m && 2*j!=m) {++regular;continue;}
        if (3*j==m) ++third; else ++halfway;
        P M3=cube(M,m), M4=mul(M,M3,m), J3=cube(J,2*m);
        P R=opening ? correction(z/27,m) : P();
        for (int a:{1,2}) {
            int c=(tau+3-a)%3;
            if (!c) continue;
            int b=3*j==m ? 3-a : a;
            P X=H;
            add(X,M2,3-a);
            P L=R;
            L.resize(m);
            add(L,M4,a);
            add(L,mul(X,X,m),3-b);
            P E=J3;
            add(E,mul(M3,L,m),c,m);
            ++branches;
            int k=first(E);
            assert(k>=m);
            if (k==2*m) {
                ++raised;
                ++byResonance[2*j==m][opening];
                cerr<<z<<' '<<m<<' '<<a<<' '<<b<<' '<<c<<'\n';
            } else delayed.update(6*m+k,m,z);
        }
    }
}

int main() {
    for (int j=1; j<18; ++j) p3[j]=3*p3[j-1];
    string kind,sa,sb;
    int p,q,i,x,h,edges=0,equal=0,bound=0;
    Peak rise,diff,boundary;
    vector<bool> seen(p3[13]);
    while (cin>>kind>>p>>q>>i>>x>>h>>sa>>sb) {
        assert(i%3 && i<p3[13] && !seen[i]);
        seen[i]=true;
        assert(x+sa.size()==h+sb.size() && x+sa.size()<=16384);
        P A,B;
        for (char u:sa) A.push_back(u-'0');
        for (char u:sb) B.push_back(u-'0');
        if (kind=="ordinary") {
            ++edges;
            ordinary(i,x,h,A,B);
        } else if (kind=="equal") {
            assert(x==h && 2*int(A.size())>=x);
            P sum=A;
            add(sum,B,1);
            int r=first(sum);
            assert(2*r<x);
            rise.update(x+r,x,i);
            if (!r) {
                ++equal;
                add(A,B,2);
                int d=first(A);
                assert(3*d<x);
                diff.update(d,x,i);
            }
        } else {
            assert(kind=="boundary" && h==2*x && 4*max(p,q)==9*x);
            int b=p>q ? 1 : 2;
            assert(int(B.size())>=x && int(B[0])==b);
            P T(B.begin(),B.begin()+x);
            add(T,mul(A,A,x),3-b);
            assert(4*first(T)==x);
            int f=3*x/4;
            P V(T.begin()+x/4,T.end());
            P gap=cube(cube(A,f),f);
            add(gap,mul(V,cube(V,f),f),3-A[0]);
            int d=first(gap);
            assert(d<f);
            boundary.update(d,9*x/4,3*i+b);
            ++bound;
        }
    }
    assert(cin.eof() && edges==305854 && bound==70564);
    cout<<"boundary "<<bound<<" max gap/depth ";boundary.print();
    cout<<"equal nonrising "<<equal<<" max gap/depth ";diff.print();
    cout<<"maximum zero-rise ratio ";rise.print();
    cout<<"ordinary prefixes "<<edges<<" children regular "<<regular
        <<" third "<<third<<" half "<<halfway<<'\n';
    cout<<"resonant branches "<<branches<<" delayed at least 8m "<<raised<<'\n';
    for (int j:{0,1})
        cout<<(j ? "half" : "third")<<" retained ordinary "<<byResonance[j][0]
            <<" with auxiliary "<<byResonance[j][1]<<'\n';
    cout<<"largest delay/depth below eight ";delayed.print();
}
