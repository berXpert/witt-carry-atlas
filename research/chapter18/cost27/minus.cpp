#include <iostream>
#include <cassert>
#include <string>
#include <cstdint>
using namespace std;
int mod(int n){return (n%3+3)%3;}
uint64_t total,passes[8];
struct Row{int a[14],b[14];};
string w;
void gate(const Row &row,int raw,int h){
    ++total;
    int s=mod(row.b[0]-raw),e=s?-1:1;
    if(!s)s=1;
    int g=mod(raw*s),l=mod(s*row.a[0]);
    int u[6],L[6],a[5],v[5],d[5],b[5],f[5],z[5],T[3],J[2];
    for(int i=0;i<6;i++){
        u[i]=s*row.a[i]%3;
        L[i]=mod(s*row.b[i]+(i?g*l*u[i]:-g));
    }
    for(int i=0;i<5;i++){
        a[i]=u[i+1]+(i?g*l*u[i]+h*L[0]*L[i]:g-h*L[0]*L[0]);
        v[i]=L[i+1];
        d[i]=a[i]+(i?v[i-1]-e*l*a[i-1]:-(e==1));
        b[i]=v[i]+e*l*a[i];
        f[i]=d[i]+(i?b[i-1]-l*d[i-1]:0);
        z[i]=b[i]+l*(d[i]+f[i]);
    }
    if(mod(z[0]-l)||mod(z[1]-f[0]+1))return;
    for(int i=0;i<3;i++)T[i]=l*(z[i+2]-f[i+1]-l*z[i+1])-f[i];
    if(mod(T[0]+1))return;
    if(e==1){
        int i=0;while(i<6&&!L[i])i++;
        passes[i]++;return;
    }
    if(h==-1)return;
    for(int i=0;i<2;i++)J[i]=-l*(T[i+1]+b[i]);
    if(mod(J[0]-1)||mod(-l*(J[1]+v[0])+1))return;
    passes[7]++;
    cout<<w<<" "<<s<<" "<<g<<"\n";
}
void visit(const Row &r,int n){
#ifdef FILTER
    if(n==12){
        int l=r.a[0];
        for(int p:{1,2}){
            int s=mod(p-r.b[0]);
            if(!s)continue;
            int v=mod(s*(r.b[1]+p*l*r.a[1]));
            int q=mod(-s*l*(s*l*(v-s*p)+v-l*r.a[1]));
            if(!q)continue;
            bool ok=true;
            for(int j=2;j<=12;j++)if(mod(r.b[j]+p*l*r.a[j]))ok=false;
            if(ok){
                int prefix=0;
                for(int j=0;j<11;j++)prefix=2*prefix+w[j]-'1';
                cout<<prefix<<" "<<w.substr(11)<<" "<<p<<" "<<s<<" "<<q<<"\n";
            }
        }
        return;
    }
#endif
    if(n==13){
        for(int g:{1,2})for(int h:{-1,1})gate(r,g,h);
        return;
    }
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
    for(int i:{1,2}){
        w=to_string(i);
        visit(Row{{3-i},{i}},0);
    }
#ifndef FILTER
    assert(total==(1ULL<<29));
    cout<<"delay";
    for(auto n:passes)cout<<" "<<n;
    cout<<"\n";
#endif
}
