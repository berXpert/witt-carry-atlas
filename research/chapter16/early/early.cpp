// Extended copy of latent/prefix.cpp for lengths 4 to 12 and 406 readings.
#define main scanner_main
#include "../ancestry/scan.cpp"
#undef main

constexpr int K=405;
int ztable[8192][K+1];
P aligned(P f,int h){
    // Re-expand f(t) in powers of x=-t(1+t).
    P u(K+1);
    assert(h+K<8192);
    for(int i=h;i<=h+K;i++){
        unsigned c=f[i];
        u[i-h]=(i%2?2*c:c)%3;
        for(int j=1;j<=min(i,K+h-i);j++){
            f[i+j]=(f[i+j]+3-c*ztable[i][j]%3)%3;
        }
    }
    return u;
}
void descend(const State& s,int w,int left){
    if(left){
        int size=p3[left-1];
        for(int x=0;x<3;x++){
            int t=w*3+x;
            if(todo[(t+1)*size]>todo[t*size]) descend(child(s,x),t,left-1);
        }
        return;
    }
    P a=s[0];
    int d=ord(a);
    if(!d||d+K>=cap)return;
    out[w].d=d;
    cout<<w<<" "<<d<<" ";
    for(auto x:aligned(a,d))cout<<x;
    cout<<"\n";
}
int main(int argc,char** argv){
    assert(argc==2);
    for(int i=0;i<8192;i++){ztable[i][0]=1;for(int j=1;j<=min(K,i);j++)ztable[i][j]=(ztable[i-1][j]+ztable[i-1][j-1])%3;}
    n=stoi(argv[1]);assert(n>=4&&n<=12);
    for(int j=1;j<18;j++)p3[j]=3*p3[j-1];
    out.resize(p3[n]);todo.resize(out.size()+1);
    for(cap=128;;cap*=2){
        for(size_t i=0;i<out.size();i++){
            int pre=i/p3[n-3];
            todo[i+1]=todo[i]+(!out[i].d&&(pre==17||pre==22));
        }
        if(!todo.back())break;
        assert(cap<=16384);
        State st;P y{1,1};
        for(int i=1;i<=n+1;i++){
            int mod=p3[i+1];
            y=power(y,3,mod);
            P f(cap);
            for(int j=1;j<min(cap,p3[i]);j++)f[j]=(mod-y[j])%mod/3;
            st.push_back(move(f));
        }
        descend(st,0,n);
    }
    return 0;
}
