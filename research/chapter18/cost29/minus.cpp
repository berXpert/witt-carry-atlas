#include <iostream>
#include <cassert>
#include <string>
#include <cstdint>
using namespace std;
int mod(int n){return (n%3+3)%3;}
uint64_t total,passes[8];
struct Row{int a[16],b[16];};
string w;
#include "descent.inc"
void visit(const Row &r,int n){
#ifdef FILTER
    if(n==14){
        int l=r.a[0];
        for(int p:{1,2}){
            int s=mod(p-r.b[0]);
            if(!s)continue;
            int v=mod(s*(r.b[1]+p*l*r.a[1]));
            int q=mod(-s*l*(s*l*(v-s*p)+v-l*r.a[1]));
            if(!q)continue;
            bool ok=true;
            for(int j=2;j<=14;j++)if(mod(r.b[j]+p*l*r.a[j]))ok=false;
            if(ok){
                int prefix=0;
                for(int j=0;j<11;j++)prefix=2*prefix+w[j]-'1';
                cout<<prefix<<" "<<w.substr(11)<<" "<<p<<" "<<s<<" "<<q<<"\n";
            }
        }
        return;
    }
#endif
    if(n==15){
        int k=key(r);for(int g:{1,2})check(r,g,table[k][g-1]);total+=8;
        return;
    }
    stackrow[n]=r;
    for(int p:{1,2})for(int q:{1,2}){
        Row t{};
        t.a[0]=r.a[0];
        for(int i=0;i<=n;i++){
            t.b[i]=mod(r.b[i]+(i?p*r.a[0]*r.a[i]:-p));
            t.a[i+1]=mod(r.a[i+1]+p*r.a[0]*r.a[i]+q*t.b[0]*t.b[i]+(!i)*q*t.b[0]*t.b[0]);
        }
        w+=char('0'+p);w+=char('0'+q);
        visit(t,n+1);
        w.resize(w.size()-2);
    }
}
int main(){
    init();
    for(int i:{1,2}){
#ifndef FILTER
        if(i==2)break;
#endif
        w=to_string(i);
        visit(Row{{3-i},{i}},0);
    }
#ifndef FILTER
    assert(total==(1ULL<<33));
    cout<<"delay";
    for(auto n:passes)cout<<" "<<n;
    cout<<"\n";for(auto &c:counts){cout<<"counts";for(auto n:c)cout<<" "<<n;cout<<"\n";}
#endif
}
