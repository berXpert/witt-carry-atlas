// GNU C++17 with GMP. Compute two successive Witt responses over F_3 via ghost equations.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <gmpxx.h>
using namespace std;
using U=uint64_t;
using L=__uint128_t;
using Poly=vector<U>;
int K;
Poly cube(const Poly& a,U mod){
  int n=a.size();
  // lanes of 128 bits suffice for (K+1)*(mod-1)^2
  assert(mod< (U(1)<<54) && K<(1<<19));
  vector<L> raw(n);
  for(int j=0;j<n;j++)raw[j]=a[j];
  mpz_class A,B;
  mpz_import(A.get_mpz_t(),n,-1,sizeof(L),0,0,raw.data());
  auto unpack=[&](int length){
    mpz_fdiv_r_2exp(B.get_mpz_t(),B.get_mpz_t(),128ULL*length);
    raw.assign(length,0);
    size_t len=0;
    mpz_export(raw.data(),&len,-1,sizeof(L),0,0,B.get_mpz_t());
    for(auto &x:raw)x%=mod;
  };
  B=A*A;unpack(min(K+1,2*n-1));
  mpz_import(B.get_mpz_t(),raw.size(),-1,sizeof(L),0,0,raw.data());
  B*=A;unpack(min(K+1,3*n-2));
  return Poly(raw.begin(),raw.end());
}
pair<int,int> run(string w,int bound){
  K=bound;
  const int N=w.size()+2;
  assert(N<=32);
  vector<U> q(N+2,1);
  for(int i=1;i<=N+1;i++)q[i]=q[i-1]*3;
  w+="00";vector<Poly> powers={{1,1}};
  Poly a;
  for(int i=1;i<=N;i++){
    Poly sums(K+1);
    for(int j=0;j<i;j++){
      // Each prior power is needed to precision 3^(i-j+1). A cube gains one digit.
      auto &p=powers[j];p=cube(p,q[i-j+1]);
      for(int h=1;h<(int)p.size();h++)sums[h]+=p[h]*q[j];
    }
    Poly v(K+1);v[0]=w[i-1]-'0';
    for(int h=1;h<=K;h++){
      U z=q[i+1]+(q[i]==U(h))-sums[h]%q[i+1];
      assert(z%q[i]==0);v[h]=(z/q[i])%3;
    }
    while(v.size()>1 && !v.back())v.pop_back();
    if(i==N-1)a=v;
    if(i==N){
      a.resize(K+1);v.resize(K+1);
      int d=1,e=1;
      while(d<=K&&!a[d])d++;
      while(e<=K&&a[e]==v[e])e++;
      assert(d<=K&&e<=K);return {d,e};
    }
    powers.push_back(move(v));
  }
  abort();
}
int main(){
  string A="0101101",B="011",C="01010110101";
  string base="1212011"; // 14/9
  for(auto [s,d,e]:vector<tuple<string,int,int>>{
    {"111",6,15},{"1111",12,18},{"11111",18,36},{"111111",36,54},{"111112",45,54},
    {base,54,84},{base+A,1368,1944},{base+A+B,5832,8208},{base+A+B+"1",8208,17496},
    {base+A+B+"11",16416,24624},{base+A+B+"111",24624,49248},
    {"12011021",76,108},{"12011021"+C,8592,16416},
    {"1201212021",218,324},{"1201212021"+C,24816,47088}}){
    auto t=run(s,max(d,e));
    cout<<s<<" "<<t.first<<" "<<t.second<<endl;assert(t==make_pair(d,e));
  }
}
