// Shared-prefix version of the wider horizon arithmetic.
#define main old_main
#include "../horizon/path.cpp"
#undef main
#include <set>
set<string> prefixes;
void walk(const vector<P>& st,string w){
    if(w.size()>=14){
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
        cout<<w<<" "<<ord(a)<<" "<<ord(b)<<" "<<ord(p)<<" "<<ord(q)<<endl;
    }
    if(w.size()==21)return;
    for(char c:string("012")){
        if(!prefixes.count(w+c))continue;
        P y=st[0]; y[0]=c-'0';
        vector<P> h;
        for(size_t j=1;j<st.size();j++){
            U mod=p3[j+1];
            y=power(y,3,mod);
            P z(cap);
            for(int i=1;i<cap;i++){
                U v=st[j][i]+mod-y[i];
                assert(v%3==0);
                z[i]=v%mod/3;
            }
            h.push_back(move(z));
        }
        walk(h,w+c);
    }
}
int main(){
    cap=200000;
    string w;
    while(cin>>w){
        assert(w.size()==21);
        for(int i=1;i<=21;i++)prefixes.insert(w.substr(0,i));
    }
    for(int i=1;i<=24;i++)p3[i]=3*p3[i-1];
    vector<P> st;
    P y{1,1};
    for(int i=1;i<=23;i++){
        U mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<cap && U(j)<p3[i];j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    walk(st,"");
}
