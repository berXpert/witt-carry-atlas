// Targeted residual-ghost traversal. Use the cycle-five GMP engine's power and ord.
#define main full_scanner
#include "../ancestry/scan.cpp"
#undef main
#include <set>
unsigned base3[21]={1};
set<string> prefixes;
void traverse(const State& s, string w) {
    if(s.size()==1) return;
    for(char c: string("012")){
        if(s.size()==2 ? c!='0' : !prefixes.count(w+c)) continue;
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
        if(s.size()>2){ traverse(h,w+c); continue; }
        const P& a=s[0];
        P b=move(h[0]);
        for(int i=1;i<cap;i++) b[i]=(b[i]+3-a[i])%3;
        int d=ord(a),e=ord(b);
        assert(d&&e);
        int p=min(2*d,e),m=p;
        if(2*d==e){
            P q=power(a,2,3);
            p=m=0;
            for(int i=e;i<cap&&(!p||!m);i++){
                if(!p&&b[i]!=q[i]) p=i;
                if(!m&&(b[i]+q[i])%3) m=i;
            }
            assert(p&&m);
        }
        cout<<w<<" "<<d<<" "<<e<<" "<<p<<" "<<m<<endl;
    }
}
int main(int argc,char** argv){
    assert(argc==3);
    n=stoi(argv[1]); cap=stoi(argv[2]);
    assert(n>0&&n<=17&&cap>0&&cap<=65536);
    for(int j=1;j<21;j++) base3[j]=3*base3[j-1];
    string w;
    while(cin>>w){
        assert(w.size()==size_t(n));
        for(int j=1;j<=n;j++) prefixes.insert(w.substr(0,j));
    }
    State st; P y{1,1};
    for(int i=1;i<=n+2;i++){
        unsigned mod=base3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(unsigned j=1;j<min(unsigned(cap),base3[i]);j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    traverse(st,"");
}
