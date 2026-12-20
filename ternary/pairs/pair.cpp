// Build with -DEX=5 for cutoff 243. See README.md for memory and stack settings.
// Row zero holds the scaled response. Higher rows hold consecutive
// differences of the scaled residuals. Coefficients are stored modulo M.
#include <bits/stdc++.h>
using namespace std;
#ifndef EX
#define EX 4
#endif
constexpr int p3(int s){return s?p3(s-1)*3:1;}
constexpr int m=EX,L=2*m+1,K=p3(m),S=K,M=K*3;
using P=array<int,K+1>;using State=array<P,L>;using Req=array<int,L>;
State f[3];Req cost[3]; // row 0 is R0, the remaining rows are R_i - R_{i-1}
int mod(int a){return (a%M+M)%M;}
void init(){
  int64_t modulus=int64_t(M)*p3(L);
  array<int64_t,K+1> a{};a[0]=1;
  for(int n=1,r=0;n<=p3(L);n++){
    for(int i=min(n,K);i>=1;i--)a[i]=(a[i]+a[i-1])%modulus;
    if(n==p3(r+1)){
      for(int i=1;i<=K;i++){
        assert((a[i]*S)%n==0);
        int c=a[i]*S/n%M;
        f[1][r][i]=c; f[2][r][i]=i%2?c:mod(-c);f[0][r][i]=(n==i?c:0);
      }++r;
    }
  }
  for(int b=0;b<3;b++){
    for(int j=L-1;j>=1;j--)for(int i=1;i<=K;i++)f[b][j][i]=mod(f[b][j][i]-f[b][j-1][i]);
    f[b][0][1]=mod(f[b][0][1]-S);
    for(int j=0;j<L;j++){
      int e=1;while(e<=K&&!f[b][j][e])++e;cost[b][j]=e-1;
    }
  }
}
State start(){
    State a{};
    for(int j=0;j<L;j++)for(int k=1;k<=K;k++)a[j][k]=mod(f[0][j][k]-f[1][j][k]);
    return a;
}
void children(const State& a,int d,State *t){
    for(int b=0;b<3;b++){
        for(int i=0;i<L-1;i++)t[b][i]=a[i+1];
        t[b][L-1]={};
    }
    if(d>K)return;
    P u{},v{};
    for(int i=d;i<=K;i++){assert(a[0][i]%S==0);v[i]=u[i]=a[0][i]/S;}
    for(int k=1;k*d<=K;k++){
        if(k>1){
            P temp{};
            for(int i=(k-1)*d;i<=K-d;i++)if(v[i])
                for(int j=d;j<=K-i;j++)temp[i+j]+=v[i]*u[j];
            for(int i=k*d;i<=K;i++)v[i]=temp[i]%M;
        }
        for(int b=0;b<3;b++)for(int j=0;j<L;j++)if(int c=f[b][j][k]){
            for(int i=k*d;i<=K;i++)t[b][j][i]=mod(t[b][j][i]-c*v[i]);
        }
    }
}
struct Group{Req q;unordered_map<string,int> seen;};
array<vector<Group>,K+2> cache;
int nodes=0;long long calls=0,probes=0;
struct Node{int d,e;array<int,3> next;};
vector<Node> graph;
// Exact sparse encoding with a zero delimiter between retained rows.
// Keys are compared only within a fixed order and precision group.
string key(const State&a,const Req&q,int d){
    string k; k.reserve(96);
    for(int j=0;j<L;j++){
        for(int i=(j?1:d);i<=q[j];i++)if(a[j][i]){
            int v=i*M+a[j][i];
            k.push_back(char(v>>16));k.push_back(char(v>>8));k.push_back(char(v));
        }
        k.append(3,0);
    }
    return k;
}
// When u changes by t^(h+1), every k-th power changes by terms with
// degree at least (k-i)d + i(h+1) weighted by binom(k,i).
array<array<array<int,K+1>,L>,3> first;
void init_req(){
    int pas[K+1][K+1]={};pas[0][0]=1;
    for(int k=1;k<=K;k++){
        pas[k][0]=1;
        for(int i=1;i<=k;i++)pas[k][i]=(pas[k-1][i-1]+pas[k-1][i])%M;
    }
    for(int b=0;b<3;b++)for(int j=0;j<L;j++)for(int i=1;i<=K;i++){
        int k=i;
        while(k<=K && f[b][j][k]*pas[k][i]%M==0)k++;
        first[b][j][i]=k;
    }
}
void require(Req&r,const Req&h,int b,int d){
    for(int j=0;j<L;j++){
        for(int i=1;i*(r[0]+1)<=h[j];i++){
            int k=first[b][j][i];
            if(k*d<=h[j])r[0]=max(r[0],(h[j]-(k-i)*d)/i);
        }
        if(j+1<L)r[j+1]=max(r[j+1],h[j]);
    }
}
array<bool,K+2> active{};
string path;int vg[K+1];
// Depth-first exploration. Each result includes sufficient input
// precision to guarantee the same order along every continuation.
pair<int,Req> visit(const State&a){
    calls++;
    int d=1;while(d<=K&&!a[0][d])d++;
    if(!active[d]){active[d]=true;if(d==K)cerr<<"HIT "<<path<<endl;}
    for(auto &g:cache[d]){
        probes++;
        auto it=g.seen.find(key(a,g.q,d));if(it!=g.seen.end())return {it->second,g.q};
    }
    if(path.size()>=2000){cerr<<path<<" "<<d<<endl;abort();}
    State t[3];children(a,d,t);
    Req q{};q[0]=min(d,K);
    int e=1;while(e<=K && a[0][e]==t[0][0][e])++e;
    int stop=min(e,K);
    q[1]=stop;
    q[0]=max(q[0],stop-2*d);
    Node node{d,e,{-1,-1,-1}};
    for(int b=0;b<3;b++)if(t[b]!=a){
        path+=char('0'+b);
        auto [id,h]=visit(t[b]);path.pop_back();
        node.next[b]=id;require(q,h,b,d);
    }
    int id=graph.size();
    for(int b=0;b<3;b++)if(node.next[b]<0){
        assert(b==0||d>K);
        Req r;
        do{r=q;require(q,r,b,d);}while(r!=q);
        node.next[b]=id;
    }
    // For 3 not dividing d, a change of variable can align the high
    // coefficients of the first row without changing any needed digit
    // in the difference rows. See the substitution lemma in README.md.
    if(d%3 && d<K && q[0]>d){
        int extra=0;
        for(int j=1;j<L;j++)for(int i=1;i+extra<=q[j];i++)if(a[j][i]){
            int c=a[j][i];
            for(int k=1;i+(extra+1)*k<=q[j];k++){
                // v3 of binom(i,k) is at least v3(i)-v3(k)
                if((int64_t(c)*i)%(M*vg[k]))extra=max(extra,(q[j]-i)/k);
            }
        }
        q[0]=min(q[0],d+extra);
    }
    graph.push_back(node);if(graph.size()%100000==0)cerr<<graph.size()<<" "<<probes<<" "<<path.size()<<endl;
    for(auto &g:cache[d])if(g.q==q){g.seen.emplace(key(a,q,d),id);return {id,q};}
    cache[d].push_back(Group{q,{}});
    cache[d].back().seen.emplace(key(a,q,d),id);return {id,q};
}
int main(){
    for(int i=1;i<=K;i++)vg[i]=(i%3?1:3*vg[i/3]);
    init();init_req();
    int id=visit(start()).first;
    cout<<"states "<<graph.size()<<" calls "<<calls<<" probes "<<probes<<endl;
    cout<<"gaps ";for(int i=1;i<=K;i++)if(!active[i])cout<<i<<" ";cout<<endl;
    ofstream out("graph"+to_string(K)+".bin",ios::binary);
    out.write((char*)graph.data(),sizeof(Node)*graph.size());
    cout<<"root "<<id<<endl;
}
