#define main horizon_main
#include "../horizon/path.cpp"
#undef main
int main(int argc,char**argv){
    assert(argc==3);
    string w=argv[1];
    cap=stoi(argv[2]);
    int n=w.size();
    assert(n>0&&n<=21&&cap>5&&cap<=320000);
    for(int i=1;i<=24;i++)p3[i]=3*p3[i-1];
    vector<P> st;
    P y{1,1};
    for(int i=1;i<=n+2;i++){
        U mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<cap&&U(j)<p3[i];j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(move(f));
    }
    for(char c:w){
        y=st[0]; y[0]=c-'0';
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
        cout<<ord(st[0])<<" ";
    }
    const P& a=st[0];
    P b=power(a,3,9);
    for(int i=1;i<cap;i++){
        U v=st[1][i]+9-b[i];
        assert(v%3==0);
        b[i]=(v/3+3-a[i])%3;
    }
    P s=power(a,5,3),t=power(b,3,3);
    for(int i=0;i<cap;i++)s[i]=(s[i]+t[i])%3;
    int d=ord(a),e=ord(b);
    assert(d&&e&&ord(s));
    cout<<e<<" "<<a[d]<<" "<<b[e]<<" "<<ord(s)-5*d<<"\n";
}
