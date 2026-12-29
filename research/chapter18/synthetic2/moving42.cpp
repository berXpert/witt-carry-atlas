// Integer histograms and character sums for all top-sensitive trits.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using I=long long;
struct Char { I u,v; };
I best(vector<Char>& h,int n){
    for(int r=1;r<n;r*=3)for(int i=0;i<n;i+=3*r)for(int j=i;j<i+r;++j){
        auto [u,v]=h[j];auto [x,y]=h[j+r];auto [s,t]=h[j+2*r];
        h[j]={u+x+s,v+y+t};
        h[j+r]={u-y+t-s,v+x-y-s};
        h[j+2*r]={u+y-x-t,v-x+s-t};
    }
    I b=0;
    for(int k=n/9;k<n;++k){
        auto [u,v]=h[k];
        b=max({b,abs(2*u-v),abs(2*v-u),abs(u+v)});
    }
    return b;
}
int main(){
    vector<int> g[12];
    for(auto& a:g){int n;cin>>n;a.resize(n);for(int& j:a)cin>>j;}
    int init[2][4][2];
    for(auto& a:init)for(auto& b:a)cin>>b[0]>>b[1];
    assert(cin);
    int n=1;
    for(int m=1;m<=6;++m){
        n*=9;
        int N=int(5.32685*m+0.5);
        vector<int> link[3][3];
        for(int z=0;z<3;++z)for(int w=0;w<3;++w)if(w!=z){
            int p=(z+3-w)%3;
            for(int i=0;i<n;++i){
                int out=0,c=p-w;
                for(int a=1;a<n;a*=9){
                    int x=i/a%3,y=(i/a/3+p*x)%3;
                    out+=a*((x+c+3)%3+3*y);
                    c=p*x+(w?y:0);
                }
                link[z][w].push_back(out);
            }
        }
        for(int l=0;l<2;++l){
            vector<I> a(n*12),b(n*12);
            for(auto& p:init[l])++a[p[0]*n+p[1]];
            for(int t=0;t<N;++t){
                fill(b.begin(),b.end(),0);
                for(int i=0;i<12;++i)for(int j:g[i]){
                    auto& f=link[i/4][j/4];
                    for(int k=0;k<n;++k)if(a[i*n+k])b[j*n+f[k]]+=a[i*n+k];
                }
                swap(a,b);
            }
            vector<Char> total(n),h(n);
            I top=0,den=1;
            for(int i=0;i<12;++i){
                for(int k=0;k<n;++k){h[k]={a[i*n+k],0};total[k].u+=h[k].u;}
                I val=best(h,n),d=h[0].u;
                if(d && (__int128)val*den>(__int128)top*d){top=val;den=d;}
            }
            I v=best(total,n);
            cout<<l+1<<" "<<m<<" "<<N<<" "<<total[0].u<<" "<<v<<" "<<top<<" "<<den<<endl;
        }
    }
}
