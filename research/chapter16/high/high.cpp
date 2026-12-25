// Use only the exact GMP power implementation of the residual scanner.
#define main scanner_main
#include "../ancestry/scan.cpp"
#undef main

string prefix;
void read_high(const State& st,int k){
    if(k==n){
        for(int j=1;j<=n;j++){
            int index=p3[n+1]-p3[j]-2*(n+1-j);
            cout << st.front()[index];
        }
        cout<<"\n";
        return;
    }
    for(int digit=0;digit<3;++digit){
        if(k<prefix.size()&&digit!=prefix[k]-'0')continue;
        if(k==n-1&&digit>0)continue;
        P a=st.front();
        a[0]=digit;
        State next;
        for(unsigned j=1;j<st.size();++j){
            int mod=p3[j+1];
            cap=st[j].size();
            a=power(a,3,mod);
            P r(cap);
            for(int i=1;i<cap;i++){
                unsigned b=st[j][i]+mod-a[i];
                assert(b%3==0);
                r[i]=b/3%(mod/3);
            }
            next.push_back(move(r));
        }
        if(k+1==n){
            unsigned leading=st.front().back();
            assert(leading!=0);
            for(int t=0;t<3;t++){
                if(t){
                    auto &v=next.front()[2*p3[n]-2];
                    v=(v+2)%3;
                }
                read_high(next,k+1);
            }
        }else read_high(next,k+1);
    }
}
int main(int argc,char**argv){
    assert(argc==2||argc==3);
    if(argc==3)prefix=argv[2];
    n=stoi(argv[1]);
    assert(1<=n&&n<=10);
    for(int i=1;i<18;++i)p3[i]=3*p3[i-1];
    P a{1,1};
    State st;
    for(int i=1;i<=n+1;i++){
        cap=p3[i]+1;
        int mod=p3[i+1];
        a=power(a,3,mod);
        P r(cap-1);
        for(int j=1;j<cap-1;j++){
            assert(a[j]%3==0);
            r[j]=(mod-a[j])%mod/3;
        }
        st.push_back(move(r));
    }
    read_high(st,0);
}
