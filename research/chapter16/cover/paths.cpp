// Same arithmetic as origins/samples.cpp with shared prefixes and all edges from 14.
#define main original_main
#include "../ancestry/scan.cpp"
#undef main
#include <set>
unsigned base3[21]={1};
set<string> prefixes;
#include <sstream>
#ifdef CERT
#include "cert.hpp"
#endif
void walk(const State& s,const string& w,ostringstream& out){
#ifndef CERT
    if(w.size()>=14){
        const P& a=s[0];
        P b=power(a,3,9),q=power(a,2,3);
        int d=ord(a),e=0,p=0,m=0;
        for(int i=1;i<cap && !(e&&p&&m);i++){
            unsigned v=s[1][i]+9-b[i];
            assert(v%3==0);
            int t=(v/3+3-a[i])%3;
            if(t&&!e)e=i;
            if(t!=int(q[i])&&!p)p=i;
            if((t+q[i])%3&&!m)m=i;
        }
        assert(d&&e&&p&&m);
        out<<w<<" "<<d<<" "<<e<<" "<<p<<" "<<m<<"\n";
    }
    if(w.size()==17)return;
#endif
    for(char c:string("012")){
        if(!prefixes.count(w+c))continue;
        P y=s[0]; y[0]=c-'0';
        State h;
        for(int j=1;j<int(s.size());j++){
            unsigned mod=base3[j+1];
            y=power(y,3,mod);
            P z(cap);
            for(int k=1;k<cap;k++){
                unsigned v=s[j][k]+mod-y[k];
                assert(v%3==0);
                z[k]=v%mod/3;
            }
            h.push_back(move(z));
        }
#ifdef CERT
        if(w.size()==15){certify(s[0],h,w+c,out);continue;}
#endif
        walk(h,w+c,out);
    }
}
int main(){
    cap=40000;
#ifdef CERT
    cap=43740;
    for(int j=1;j<18;j++)p3[j]=3*p3[j-1];
#endif
    for(int j=1;j<21;j++)base3[j]=3*base3[j-1];
    string w;
    while(cin>>w){
        assert(w.size()==17);
        for(int j=1;j<=17;j++)prefixes.insert(w.substr(0,j));
    }
    State st; P y{1,1};
    for(int i=1;i<=19;i++){
        unsigned mod=base3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(unsigned j=1;j<min(unsigned(cap),base3[i]);j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    ostringstream out;
    walk(st,"",out);
    cout<<out.str();
}
