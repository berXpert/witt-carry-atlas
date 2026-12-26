#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
int pc(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int n,m;
int d[120];
U pivot,full;
vector<U> cuts,previous,found,chain;
void visit(U s,U avail,int k,int t){
 int best=9999,req=0;
 U hit=0;
 for(U x:cuts){
    int r=t-pc(x&s);
    if(r<=0) continue;
    U y=x&avail;
    int c=pc(y);
    if(r>k||c<r)return;
    if(c==r){visit(s|y,avail^y,k-r,t);return;}
    if(c-r<best){best=c-r;hit=y;req=r;}
 }
 if(!hit){
    found.push_back(s);
    for(U x:previous)if((s&x)==x){chain.push_back(s);break;}
    return;
 }
 while(pc(hit)>=req){
    U bit=hit&-hit;
    hit^=bit;avail^=bit;
    visit(s|bit,avail,k-1,t);
 }
}
int main(int argc,char**argv){
 cin>>n>>m;full=(U(1)<<n)-1;
 for(int i=0;i<n;i++)cin>>d[i];
 for(int i=0;i<n;i++){int b;cin>>b;if(b)pivot|=U(1)<<i;}
 for(int j=0;j<m;j++){
   U x=0;for(int i=0;i<n;i++){int b;cin>>b;if(b)x|=U(1)<<i;}
   cuts.push_back(x);
 }
 sort(cuts.begin(),cuts.end(),[](U x,U y){return pc(x)==pc(y)?x<y:pc(x)<pc(y);});
 previous={pivot};
 for(int t=2;t<=min(atoi(argv[1]),pc(cuts[0]));t++){
    for(int k=0;;k++){
        visit(pivot,full^pivot,k,t);
        if(found.size()){
          cout<<t<<' '<<k+pc(pivot)<<' '<<found.size()<<' '<<chain.size()<<" |";
          for(int i=0;i<n;i++)if((found[0]>>i)&1)cout<<' '<<d[i];
          cout<<endl;
          previous=chain;chain.clear();found.clear();break;
        }
    }
 }
}
