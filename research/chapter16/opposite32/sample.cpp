// Exact full-polynomial replay with GMP Kronecker substitution.
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Row=vector<int>;
int pow3(int k){int a=1;while(k--)a*=3;return a;}
Row cube(const Row& f,int mod){
    unsigned long long b=f.size()*f.size();
    __uint128_t bound=(__uint128_t)b*(mod-1)*(mod-1)*(mod-1);
    int width=0;
    while(bound){++width;bound>>=8;}
    assert(width<=16);
    vector<unsigned char> bytes((3*f.size()-2)*width);
    int off=0;
    for(int v:f){
        assert(0<=v && v<mod);
        for(int r=0;r<width;r++){bytes[off++]=v%256;v/=256;}
        assert(!v);
    }
    mpz_t z;mpz_init(z);mpz_import(z,off,-1,1,0,0,bytes.data());
    mpz_pow_ui(z,z,3);
    assert(mpz_sizeinbase(z,2)<=8*bytes.size());
    fill(bytes.begin(),bytes.end(),0);
    mpz_export(bytes.data(),nullptr,-1,1,0,0,z);mpz_clear(z);
    Row g(3*f.size()-2);
    off=bytes.size();
    for(int i=int(g.size())-1;i>=0;--i)
        for(int r=0;r<width;r++)g[i]=(256*g[i]+bytes[--off])%mod;
    return g;
}
// Reuse each previous coordinate's cubed powers on its entire prefix subtree.
// Sums are residues modulo M of the known terms in each future ghost.
Row response(int n,int x){
    static int M=pow3(n+2);
    static vector<vector<Row>> subtotal(n+2,vector<Row>(n+2));
    static vector<int> keys(n+1,-1);
    int c=1;
    for(int k=0;k<=n+1;k++){
        int scale=pow3(k),digit=(k>=1 && k<n) ? x/pow3(n-1-k)%3 : 0;
        c+=scale*(digit==2?-1:digit);
        int key=x/pow3(max(0,n-1-k));
        if(k<=n && keys[k]==key)continue;
        Row v(scale+1); v[0]=c;v.back()=1;
        if(k){
            auto& old=subtotal[k-1][k];
            for(int i=0;i<=scale;i++){
                int y=v[i]-old[i];
                assert(y%scale==0);v[i]=((y%M+M)%M)/scale;
            }
            assert(v.back()==0);v.pop_back();
        }
        if(k==n+1)return v;
        keys[k]=key;
        for(int l=k+1;l<=n+1;l++){
            v=cube(v,M/scale);
            auto& sum=subtotal[k][l];
            if(k)sum=subtotal[k-1][l];else sum.assign(pow3(l)+1,0);
            for(int i=0;i<int(v.size());i++)sum[i]=(sum[i]+scale*v[i])%M;
        }
    }
    abort();
}
// Independent spot checks using the two-slot formula on F(1+t).
int main(int argc,char** argv){
    assert(argc==2);
    int n=atoi(argv[1]); assert(n>=3 && n<=11);
    int N=pow3(n+1), q=pow3(n), size=pow3(n-1);
    for(int x : {0,1,size/4,size/2,size-2,size-1}){
        auto f=response(n,x);
        int intercept=f[N-q-2];
        for(int t=1;t<N;t*=3)
            for(int s=0;s<N;s+=3*t)
                for(int i=s;i<s+t;i++){
                    f[i]=(f[i]+f[i+t]+f[i+2*t])%3;
                    f[i+t]=(f[i+t]+2*f[i+2*t])%3;
                }
        int d=(4-f[q-1])%3, e=(f[2*q-2]+f[q-1]+2)%3;
        assert((d+e+2)%3==intercept);
        cout<<n<<' '<<x<<' '<<d<<' '<<e<<' '<<intercept<<endl;
    }
}
