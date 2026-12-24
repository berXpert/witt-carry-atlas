// Search for cubic points by splitting the four square factors.
// Discovery only. Exact witnesses are independently checked in PARI.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;
using Z = int64_t;
struct R {
    Z a,b,c;
    R operator+(R y) const {return {a+y.a,b+y.b,c+y.c};}
    R operator-(R y) const {return {a-y.a,b-y.b,c-y.c};}
    R operator*(R y) const {
        Z t3=b*y.c+c*y.b,t4=c*y.c;
        return {a*y.a-t3, a*y.b+b*y.a+3*t3-t4, a*y.c+b*y.b+c*y.a+3*t4};
    }
    int mod(int p,int x) const { return ((a+x*(b+c*x))%p+p)%p; }
};
ostream& operator<<(ostream& os,R x) {return os<<"["<<x.a<<","<<x.b<<","<<x.c<<"]";}
const R two{2,0,0};

// At a root x of the cubic modulo p, table[s*p+i] tests all residues
// i+j of the first parameter in one word. The second parameter is s.
struct Sieve {
    int p,x;
    vector<uint64_t> table;
    Sieve(int p1,int x1,int h,R A,R B,R C,R u,R w):p(p1),x(x1) {
        int a=A.mod(p,x), b=B.mod(p,x), c=C.mod(p,x), v=u.mod(p,x), f=w.mod(p,x);
        table.resize(p*p);
        vector<bool> squares(p);
        for(int j=0;j<p;j++)squares[j*j%p]=true;
        for(int s=0;s<p;s++){
            vector<bool> good(p);
            for(int r=0;r<p;r++){
                Z z=2*a*r*r-c*s*s, m=4*a*v*r-2*c*f*s;
                Z y=(v*z-r*m)%p,t=(f*z-s*m)%p;
                good[r]=squares[((b*(a*y*y-c*t*t))%p+p)%p];
            }
            for(int i=0;i<p;i++){
                uint64_t k=0;
                for(int j=0;j<=2*h;j++)if(good[(i+j)%p])k|=1ULL<<j;
                table[s*p+i]=k;
            }
        }
    }
};
void search(int d,int h,R A,R B,R C,R D,R u,R w,R z){
    R eq=A*two*u*u-C*w*w-D*z*z;
    assert(!eq.a&&!eq.b&&!eq.c && 2*h<64);
    vector<Sieve> tests;
    for(int p:{17,19,37,53,71,73,89,107,109,127,163,179,181,197})if(d%p){
        for(int i=0;i<p;i++)if((i*i*i-3*i+1)%p==0)tests.emplace_back(p,i,h,A,B,C,u,w);
    }
    assert(tests.size()>=4);
    // Scan the five other coefficients, identifying (r,s) with (-r,-s).
    int L=2*h+1;
    vector<vector<int>> shift(tests.size(),vector<int>(L*L));
    for(int i=0;i<int(tests.size());i++)for(int j=0;j<L*L;j++)shift[i][j]=R{-h,j%L-h,j/L-h}.mod(tests[i].p,tests[i].x);
    vector<const uint64_t*> ptr(tests.size());
    for(int b=0;b<L*L*L;b++) {
        R s{b%L-h,b/L%L-h,b/(L*L)-h};
        if(s.c<0||(!s.c&&s.b<0)||(!s.c&&!s.b&&s.a<=0))continue;
        for(int i=0;i<int(tests.size());i++)ptr[i]=&tests[i].table[tests[i].p*s.mod(tests[i].p,tests[i].x)];
        for(int j=0;j<L*L;j++) {
            uint64_t mask=ptr[0][shift[0][j]]&ptr[1][shift[1][j]]&ptr[2][shift[2][j]]&ptr[3][shift[3][j]];
            for(int i=4;mask&&i<int(tests.size());i++) mask&=ptr[i][shift[i][j]];
            while(mask) {
                int a=__builtin_ctzll(mask);mask&=mask-1;
                R r{a-h,j%L-h,j/L-h};
                R t=A*two*r*r-C*s*s, m=(A*two*u*r-C*w*s)*two;
                R U=u*t-r*m, W=w*t-s*m;
                R X=A*U*U,Y=X-C*W*W;
                if(X.a*(__int128)Y.b==Y.a*(__int128)X.b && X.a*(__int128)Y.c==Y.a*(__int128)X.c && X.b*(__int128)Y.c==Y.b*(__int128)X.c)continue;
                cout<<"["<<d<<","<<X<<","<<Y<<","<<r<<","<<s<<"]"<<endl;
                return;
            }
        }
    }
    cerr<<"No witness at d="<<d<<endl;
    exit(1);
}

int main(){
    // d, coefficient cutoff, A, B, C, D, u, w, z
    search(731,8,{6,-2,-3},{43,0,0},{3,3,-5},{1,0,0},
           {1,0,0},{2,-1,-1},{1,1,0});
    search(1178,17,{20,-5,-9},{31,0,0},{4,0,-2},{5,0,-1},
           {2,-1,0},{2,2,-1},{4,0,-2});
    search(1073,27,{0,1,0},{232,-29,-58},{-2,10,4},{4,-2,2},
           {1,1,0},{1,-1,0},{0,1,0});
}
