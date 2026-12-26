// Exact ghost calculations for 120 and 210 followed by an odd number of units.
#define main atlas_main
#include "../../chapter16/ancestry/scan.cpp"
#undef main
#include <string>
#include <map>
void walk(const State& s,string w){
    if(int(w.size())<n){
        for(int x:{1,2}) walk(child(s,x),w+char('0'+x));
        return;
    }
    const auto& a=s[0];
    auto h=child(s,0);
    int d=ord(a); assert(d==8*p3[(n-4)/2]);
    cout<<w<<" ";
    for(int j=0;j<3*d;j++)cout<<char('0'+a[j]%3);
    cout<<" ";
    for(int j=0;j<4*d;j++)cout<<char('0'+(h[0][j]+3-a[j])%3);
    cout<<"\n";
}
int main(int argc,char** argv){
    assert(argc==2);
    n=stoi(argv[1]);assert(n==8||n==10||n==12||n==14);
    for(int j=1;j<18;j++) p3[j]=3*p3[j-1];
    cap=32*p3[(n-4)/2];
    State st; P y{1,1};
    for(int i=1;i<=n+2;i++){
        int mod=p3[i+1]; y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<min(cap,p3[i]);j++){
            assert(y[j]%3==0);f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    for(string prefix:{"120","210"}){
        State s=st;
        for(char x:prefix)s=child(s,x-'0');
        walk(s,prefix);
    }
}
