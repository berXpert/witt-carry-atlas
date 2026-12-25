// Residual ghost traversal with 64-bit residues and variable-width GMP slots.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
using namespace std;
using U=uint64_t;
using P=vector<U>;
int cap;
U p3[25]={1};
P power(const P& f,int exp,U mod){
    int n=f.size();
    while(n>1&&!f[n-1])--n;
    U mx=*max_element(f.begin(),f.begin()+n);
    if(!mx)return P(cap);
    mpz_class bound=mx;
    for(int j=1;j<exp;j++)bound*=n*mx;
    int bytes=(mpz_sizeinbase(bound.get_mpz_t(),2)+7)/8;
    vector<unsigned char> buf(cap*bytes);
    for(int i=0;i<n;i++)for(int j=0;j<min(8,bytes);j++)
        buf[i*bytes+j]=f[i]>>(8*j);
    mpz_class x;
    mpz_import(x.get_mpz_t(),n,-1,bytes,-1,0,buf.data());
    mpz_pow_ui(x.get_mpz_t(),x.get_mpz_t(),exp);
    mpz_fdiv_r_2exp(x.get_mpz_t(),x.get_mpz_t(),8*bytes*cap);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,bytes,-1,0,x.get_mpz_t());
    P a(cap);
    for(size_t i=0;i<used;i++){
        U r=0;
        for(int j=bytes-1;j>=0;j--)r=(256*r+buf[i*bytes+j])%mod;
        a[i]=r;
    }
    return a;
}
int ord(const P& f){
    for(int i=1;i<cap;i++)if(f[i])return i;
    return 0;
}
int main(int argc,char** argv){
    assert(argc==3);
    string w=argv[1];
    cap=stoi(argv[2]);
    int n=w.size();
    assert(n>=1 && n<=21 && cap>=3 && cap<=320000);
    for(int i=1;i<=24;i++)p3[i]=3*p3[i-1];
    vector<P> st;
    P y{1,1};
    for(int i=1;i<=n+2;i++){
        U mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<cap && U(j)<p3[i];j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    for(int k=0;k<n;k++){
        y=st[0]; assert(w[k]>='0'&&w[k]<='2'); y[0]=w[k]-'0';
        for(size_t j=1;j<st.size();j++){
            U mod=p3[j+1];
            y=power(y,3,mod);
            for(int i=1;i<cap;i++){
                U v=st[j][i]+mod-y[i];
                assert(v%3==0);
                st[j-1][i]=v%mod/3;
            }
        }
        st.pop_back();
        const P& a=st[0];
        P b=power(a,3,9),s=power(a,2,3),p(cap),q(cap);
        for(int i=1;i<cap;i++){
            U v=st[1][i]+9-b[i];
            assert(v%3==0);
            b[i]=(v/3+3-a[i])%3;
            p[i]=(b[i]+3-s[i])%3;
            q[i]=(b[i]+s[i])%3;
        }
        assert(ord(a)&&ord(b)&&ord(p)&&ord(q));
        cout<<w.substr(0,k+1)<<" "<<ord(a)<<" "<<ord(b)<<" "<<ord(p)<<" "<<ord(q)<<endl;
    }
}
