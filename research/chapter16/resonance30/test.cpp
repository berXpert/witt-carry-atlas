// Compare the principal parts over F_3[F], where F cubes a Laurent polynomial.
// Input: Cycle 29 ordinary.py, n=12 or n=13.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using P=vector<int>;

P mul(const P& a,const P& b,int n) {
    P p(n);
    for(int i=0; i<n && i<int(a.size()); ++i) if(a[i])
        for(int j=0; j+i<n && j<int(b.size()); ++j) p[i+j]+=a[i]*b[j];
    for(auto& c:p) c%=3;
    return p;
}

// Exponents of the half-variable, t^(1/2), grouped by their prime-to-three part.
P row(const P& p,int k) {
    P q;
    for(int j=k; j<int(p.size()); j*=3) q.push_back(p[j]);
    return q;
}

bool dependent(const P& x,const P& y,int m) {
    int k=m;
    while(k%3==0) k/=3;
    P a=row(x,k), b=row(y,k);
    assert(a.back());
    for(int j=1; j<=m; ++j) if(j%3 && (x[j] || y[j] || j<=m/3)){
        P u=row(x,j), v=row(y,j);
        int count=a.size()+u.size();
        if(mul(a,v,count)!=mul(b,u,count)) return false;
    }
    return true;
}

bool cancel(const P& x,const P& y,int m,int a,int b,int c,int sign) {
    for(int j=1; j<=m; ++j){
        int v=(j%3 ? 0 : y[j/3])+sign*(c*(a-b)*x[j]+b*y[j]);
        if(v%3) return false;
    }
    return true;
}

int main(int argc,char** argv) {
    assert(argc==2);
    int n=stoi(argv[1]);
    assert(n==12 || n==13);
    string line,A,B;
    getline(cin,line);
    getline(cin,line);
    int i,m,h,total=0;
    struct Stats {int count=0,cube=0,rank1=0,signs=0,live=0,shorter=0,square=0;};
    Stats data[2][2]{};
    while(cin>>i>>m>>h>>A>>B) {
        assert(0<m && 4*m<=16384 && i%3 && i/3%3 && h>=2*m && h<3*m);
        assert(int(A.size())>=3*m && int(B.size())>=4*m-h);
        ++total;
        int d=2*m;
        P M(d),J(d);
        for(int l=0;l<d;++l) M[l]=A[l]-'0';
        int tau=h==2*m ? B[0]-'0' : 0, sign=M[0];
        P M2=mul(M,M,d);
        for(int l=0;l<d;++l){
            int val=l<h-2*m ? 0 : B[l+2*m-h]-'0';
            J[l]=(val+(3-tau)*M2[l])%3;
        }
        int j=find_if(J.begin(),J.end(),[](int x){return x!=0;})-J.begin();
        assert(3*j==m || 2*j==m);
        bool half=2*j==m;
        Stats& stat=data[half][tau!=0];
        ++stat.count;
        bool cube=true;
        if(!tau) {
            for(int l=0; l<(half ? (m+1)/2 : m); ++l)
                if((m+l)%3 && M[l]) cube=false;
            stat.cube+=cube;
        }
        int f=(m+1)/2;
        P x(m+1),y(m+1);
        if(!half) {
            // R=1/sqrt(sign*M/t^m) satisfies R=(sign*M/t^m)*R^3.
            P r(f),r3(f);
            r[0]=1;
            for(int l=1;l<f;++l) {
                for(int k=0; 3*k<=l; ++k) r[l]+=M[l-3*k]*r[k];
                r[l]=r[l]*sign%3;
            }
            for(int l=0;3*l<f;++l) r3[3*l]=r[l];
            P Y=mul(J,mul(mul(r,r,f),r3,f),f);
            for(int l=0;l<f;++l) {
                x[m-2*l]=r[l];
                y[m-2*l]=Y[l];
            }
            assert(y[m/3]);
            stat.rank1+=dependent(x,y,m);
        }
        for(int a:{1,2}) {
            int c=(tau+3-a)%3;
            if(!c) continue;
            int b=half ? a : 3-a;
            ++stat.signs;
            if(!half) {
                stat.live+=cancel(x,y,m,a,b,c,sign);
                continue;
            }
            bool shortR=i/9%3 && !(i/27%3);
            if((sign*b%3==1)!=shortR) continue;
            ++stat.live;
            if(shortR) {++stat.shorter; continue;}
            // Compare squares relative to 5m below the 13m/2 cutoff.
            int d=3*m/2;
            P D(d);
            for(int l=0;l<d;++l) {
                int e=l-m/2;
                int z=e>=0 && e%3==0 ? M[e/3] : 0;
                D[l]=(J[l+m/2]+sign*(c-b+3)*z)%3;
            }
            P M3(d);
            for(int l=0;3*l<d;++l) M3[3*l]=M[l];
            P sq=mul(D,D,d), M5=mul(M2,M3,d);
            bool ok=true;
            for(int l=0;l<d;++l) {
                int z=l>=m && (l-m)%3==0 ? M2[(l-m)/3] : 0;
                if((sq[l]-sign*M5[l]+z)%3){ok=false;break;}
            }
            stat.square+=ok;
        }
    }
    assert(cin.eof() && total==(n==12 ? 47322 : 163558));
    cout<<"prefix length "<<n<<" total "<<total<<"\n";
    for(int j=0;j<2;++j) for(int t=0;t<2;++t) {
        auto s=data[j][t];
        cout<<(j ? "5/2" : "7/3")<<(t ? " tie" : " above")<<" prefixes "<<s.count;
        if(!t) cout<<" cube "<<s.cube;
        if(!j) cout<<" rank-one "<<s.rank1;
        cout<<" signs "<<s.signs<<" live "<<s.live;
        if(j) cout<<" short correction "<<s.shorter<<" square passes "<<s.square;
        cout<<"\n";
    }
}
