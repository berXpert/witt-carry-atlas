// Ordinary low-to-high residual coordinates, including all degrees.
#define main census_main
#include "../ancestry/scan.cpp"
#undef main
#include <string>
vector<string> probes;
void walk(const State& st,int w,int left){
    if(left>1){
        for(int b=0;b<3;b++) walk(child(st,b),3*w+b,left-1);
        return;
    }
    // Three final digits independently. No use of triangularity.
    for(int b=0;b<3;b++){
        State h=child(st,b);
        for(int i=1;i<=n;i++) probes[3*w+b]+=char('0'+h[0][cap-p3[i]-2*(n+1-i)]);
    }
}
int main(int argc,char** argv){
    assert(argc==2);
    n=stoi(argv[1]); assert(n>=3&&n<=9);
    for(int i=1;i<18;i++)p3[i]=3*p3[i-1];
    cap=p3[n+1];
    State st;
    P y{1,1};
    for(int j=1;j<=n+1;j++){
        int mod=p3[j+1];
        y=power(y,3,mod);
        P f(cap);
        for(int i=1;i<p3[j];i++){
            assert(y[i]%3==0);
            f[i]=(mod-y[i])%mod/3;
        }
        st.push_back(move(f));
    }
    probes.resize(p3[n]);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<9;i++)
        walk(child(child(st,i/3),i%3),i,n-2);
    for(auto& row:probes)cout<<row<<'\n';
}
