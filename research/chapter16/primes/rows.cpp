// Exact integral ghost recursion, nonconstant coefficients only.
#define main old_main
#include "../ancestry/scan.cpp"
#undef main
int p,pk[16]={1};
void walk(const State& st,string word){
    int m=word.size()+1;
    if(m==n+1){
        for(int i=1;i<=n;i++)cout<<st[0][cap-pk[i]-(p-1)*(m-i)];
        cout<<'\n';
        return;
    }
    for(int x=0;x<p;x++){
        State next;
        P g=st[0];g[0]=x;
        for(int i=1;i<int(st.size());i++){
            int mod=pk[i+1];
            g=power(g,p,mod);
            P h(cap);
            for(int j=1;j<cap;j++){
                int v=st[i][j]+mod-g[j];
                assert(v%p==0);
                h[j]=v%mod/p;
            }
            next.push_back(move(h));
        }
        walk(next,word+char('0'+x));
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    p=stoi(argv[1]); n=stoi(argv[2]);
    assert((p==2&&n<=12)||(p==5&&n<=5)||(p==3&&n<=7));
    for(int i=1;i<=n+2;i++)pk[i]=pk[i-1]*p;
    cap=pk[n+1];
    State s;
    P f{1,1};
    for(int j=1;j<=n+1;j++){
        int mod=pk[j+1];
        f=power(f,p,mod);
        P h(cap);
        for(int i=1;i<pk[j];i++){
            assert(f[i]%p==0);
            h[i]=(mod-f[i])%mod/p;
        }
        s.push_back(move(h));
    }
    walk(s,"");
}
