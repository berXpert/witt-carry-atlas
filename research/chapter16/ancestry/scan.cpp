// C++17. Exact truncated ghost recursion; terms below the cutoff never
// depend on later terms. Revisit unresolved subtrees at doubled precision.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using P=vector<unsigned>;
using State=vector<P>;
int p3[18]={1};
struct Result {int d=0,e=0,p=0,m=0;};
vector<Result> out;
vector<int> todo;
int n,cap;
P power(const P& f,int exp,unsigned mod){
    int len=f.size();
    while(len>1&&!f[len-1]) --len;
    auto mx=*max_element(f.begin(),f.begin()+len);
    __uint128_t bound=mx;
    for(int i=1;i<exp;i++) bound*=static_cast<__uint128_t>(len)*mx;
    int bytes=1;
    while(bound>>8){++bytes; bound>>=8;}
    assert(bytes<=16);
    vector<unsigned char> buf(max(len,cap)*bytes);
    for(int i=0;i<len;i++) for(int j=0;j<min(4,bytes);j++)
        buf[i*bytes+j]=(f[i]>>(8*j))&255;
    mpz_class x;
    mpz_import(x.get_mpz_t(),len,-1,bytes,-1,0,buf.data());
    mpz_pow_ui(x.get_mpz_t(),x.get_mpz_t(),exp);
    mpz_fdiv_r_2exp(x.get_mpz_t(),x.get_mpz_t(),8*bytes*cap);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,bytes,-1,0,x.get_mpz_t());
    P r(cap);
    for(size_t i=0;i<used;i++){
        __uint128_t t=0;
        for(int j=bytes-1;j>=0;j--) t=t*256+buf[i*bytes+j];
        r[i]=t%mod;
    }
    return r;
}
State child(const State& s,int x){
    P y=s[0]; y[0]=x;
    State h;
    for(int j=1;j<int(s.size());j++){
        int mod=p3[j+1];
        y=power(y,3,mod);
        P z(cap);
        for(int k=1;k<cap;k++){
            unsigned v=s[j][k]+mod-y[k];
            assert(v%3==0);
            z[k]=v%mod/3;
        }
        h.push_back(move(z));
    }
    return h;
}
int ord(const P& a){
    for(int i=1;i<cap;i++) if(a[i]%3) return i;
    return 0;
}
void visit(const State& s,int w,int left){
    if(left){
        int size=p3[left-1];
        for(int x=0;x<3;x++){
            int t=w*3+x;
            if(todo[(t+1)*size]>todo[t*size]) visit(child(s,x),t,left-1);
        }
        return;
    }
    const P& a=s[0];
    int d=ord(a);
    if(!d) return;
    auto h=child(s,0);
    P b=move(h[0]);
    for(int i=1;i<cap;i++) b[i]=(b[i]+3-a[i])%3;
    int e=ord(b);
    if(!e) return;
    int p=min(2*d,e),m=p;
    if(2*d==e){
        P q=power(a,2,3);
        p=m=0;
        for(int i=e;i<cap&&(!p||!m);i++){
            if(!p&&b[i]!=q[i]) p=i;
            if(!m&&(b[i]+q[i])%3) m=i;
        }
        if(!p||!m) return;
    }
    out[w]={d,e,p,m};
}
int main(int argc,char** argv){
    assert(argc==2);
    n=stoi(argv[1]); assert(n>=1&&n<=14);
    for(int j=1;j<18;j++) p3[j]=3*p3[j-1];
    out.resize(p3[n]); todo.resize(out.size()+1);
    for(cap=128;;cap*=2){
        for(size_t i=0;i<out.size();i++) todo[i+1]=todo[i]+(!out[i].d);
        if(!todo.back()) break;
        cerr<<n<<" "<<cap<<" "<<todo.back()<<endl;
        assert(cap<=16384);
        State st; P y{1,1};
        for(int i=1;i<=n+2;i++){
            int mod=p3[i+1];
            y=power(y,3,mod);
            P f(cap);
            for(int j=1;j<min(cap,p3[i]);j++){
                assert(y[j]%3==0);
                f[j]=(mod-y[j])%mod/3;
            }
            st.push_back(move(f));
        }
        int k=min(4,n);
        #pragma omp parallel for schedule(dynamic,1)
        for(int w=0;w<p3[k];w++){
            int size=p3[n-k];
            if(todo[(w+1)*size]==todo[w*size]) continue;
            State s=st;
            for(int j=k-1;j>=0;j--) s=child(s,w/p3[j]%3);
            visit(s,w,n-k);
        }
    }
    for(auto r:out) cout<<r.d<<" "<<r.e<<" "<<r.p<<" "<<r.m<<"\n";
    return 0;
}
