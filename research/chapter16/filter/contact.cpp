#define main horizon_main
#include "../horizon/path.cpp"
#undef main
int main(int argc,char**argv){
    assert(argc==4);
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
    int sign=stoi(argv[3]);
    assert(sign==1||sign==2);
    P E=power(a,2,3),fifth=power(a,5,3);
    for(int i=0;i<cap;i++)E[i]=(b[i]+6-sign*E[i])%3;
    P R=power(E,2,3);
    for(int i=0;i<cap;i++)R[i]=(fifth[i]+6-sign*R[i])%3;
    assert(ord(a)&&ord(b)&&ord(E));
    cout<<ord(b)<<" "<<a[ord(a)]<<" "<<ord(E)<<" "<<(ord(R)?ord(R):cap)<<"\n";
}
