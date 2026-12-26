// Binary residual ghost traversal. Reuse only GMP packed polynomial power.
#define main old_main
#include "../ancestry/scan.cpp"
#undef main

string prefix;
void visit(const State& st,int k){
    if(k==n){
        for(int j=1;j<=n;j++)
            cout<<st[0][(2<<n)-(1<<j)-(n+1-j)];
        cout<<"\n";
        return;
    }
    for(unsigned digit=0;digit<(k+1==n?1u:2u);digit++){
        if(k<int(prefix.size())&&digit!=unsigned(prefix[k]-'0'))continue;
        P a=st.front();
        a[0]=digit;
        State next;
        for(unsigned j=1;j<st.size();++j){
            int mod=2<<j;
            cap=st[j].size();
            a=power(a,2,mod);
            P r(cap);
            for(int i=1;i<cap;i++){
                unsigned b=st[j][i]+mod-a[i];
                assert(b%2==0);
                r[i]=(b/2)%(mod/2);
            }
            next.push_back(move(r));
        }
        visit(next,k+1);
        if(k+1==n){
            assert(st.front().back()==1);
            next.front()[(1<<n)-1]^=1;
            visit(next,k+1);
        }
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    prefix=argv[2];
    n=stoi(argv[1]);
    assert(1<=n&&n<=16);
    P a{1,1};
    State st;
    for(int i=1;i<=n+1;i++){
        cap=(1<<i)+1;
        int mod=2<<i;
        a=power(a,2,mod);
        P r(cap-1);
        for(int j=1;j<cap-1;j++){
            assert(a[j]%2==0);
            r[j]=(mod-a[j])%mod/2;
        }
        st.push_back(move(r));
    }
    visit(st,0);
}
