#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
struct V {U a[4],b[4]; int t,k;};
inline U add(U a,U b,U x,U y){return (a&~(x|y))|(x&~(a|b))|(b&y);}
int main(){
    int n;
    int cut; if(!(cin>>cut>>n)||n<1||cut<1) return 2; n+=cut;
    vector<V> S(n);
    const unsigned B=1<<21;
    vector<int> head(B,-1),next(n); vector<U> seen(B/64);
    auto hash=[](U a,U b){return ((a*123456789123ULL+b)*0x9e3779b97f4a7c15ULL)>>(64-21);};
    for(int i=0;i<n;++i){
        V& v=S[i]; for(auto& a:v.a)cin>>a; for(auto& b:v.b)cin>>b;
        if(!(cin>>v.t>>v.k))return 2;
        auto h=hash(v.a[0],v.b[0]);
        seen[h>>6]|=U(1)<<(h&63);
        next[i]=head[h]; head[h]=i;
    }
    for(int i=0;i<cut;++i)for(int j=cut;j<n;++j){
        auto &u=S[i],&v=S[j];
        U a=add(u.a[0],u.b[0],v.a[0],v.b[0]),b=add(u.b[0],u.a[0],v.b[0],v.a[0]);
        auto h=hash(a,b); if(!((seen[h>>6]>>(h&63))&1))continue;
        for(int k=head[h];k!=-1;k=next[k]){
            auto& w=S[k];
            if(w.a[0]!=a||w.b[0]!=b)continue;
            bool same=true;
            for(int q=1;q<4;++q)
                if(w.a[q]!=add(u.a[q],u.b[q],v.a[q],v.b[q]) ||
                   w.b[q]!=add(u.b[q],u.a[q],v.b[q],v.a[q])) same=false;
            if(!same)continue;
            U x=u.t&7,y=u.t>>4,z=v.t&7,r=v.t>>4;
            if((add(x,y,z,r)|(add(y,x,r,z)<<4))!=U(w.t)){
                cout<<"triple "<<u.k<<" "<<v.k<<" "<<w.k<<endl;
                return 1;
            }
        }
    }
    cout<<"No triple, "<<n<<" vectors"<<endl;
}
