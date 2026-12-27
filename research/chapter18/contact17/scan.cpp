// Two pair extensions from shorter ghosts, followed by the scalar comparison.
#define WITT_COMPARE_NO_MAIN
#include "../contact14/compare.cpp"
int main(){
    std::string w;
    int l,m,n;
    std::map<std::string,Pair> cache;
    while(std::cin>>w>>l>>m>>n){
        int len=w.size();
        assert(len>=5 && len<=15 && len%2);
        int u=1;
        for(int i=1;i<len-4;i+=2) u*=3;
        int r=3*u,p=9*u;
        Series A,B;
        if(len<9){
            auto t=compute(w,6*p-1,2);
            A.assign(t[0].begin()+2*p,t[0].begin()+4*p);
            B.assign(t[1].begin()+4*p,t[1].end());
        } else {
            auto key=w.substr(0,len-4);
            if(!cache.count(key)){
                auto t=compute(key,7*u-1,2);
                cache[key]={Series(t[0].begin()+2*u,t[0].begin()+5*u),
                            Series(t[1].begin()+4*u,t[1].end())};
            }
            auto z=extend(cache.at(key),u,w[len-4]-48,w[len-3]-48,2*u);
            int a=w[len-2]-48,b=w[len-1]-48;
            auto Y=mul(z.A,z.A,5*u);
            for(int j=0;j<5*u;j++)Y[j]=(z.B[j]+(3-a)*Y[j])%3;
            A=extend(z,r,a,b,2*u).A;
            B=cube(Y,5*r);
            auto V=mul(B,Y,r);
            for(int j=0;j<r;j++)B[4*r+j]=(B[4*r+j]+b*V[j])%3;
        }
        assert(B[0]==1);
        int x=A[0];
        std::map<int,int> h;
        for(int i=0;i<=6*u;i++){
            h[81*i]+=B[p+i];
            h[2187*i]+=x*B[p+i];
            if(i<=2*u){
                h[243*i]+=A[p+i];
                h[729*i]-=x*A[p+i];
                h[2187*i]+=A[p+i];
            }
        }
        h[27*p]+=l;h[45*p]+=m;h[51*p]+=n;
        int offset=-1,trit=0;
        for(auto [i,v]:h)if(i<=51*p && v%3){
            offset=i;trit=(v%3+3)%3;break;
        }
        std::cout<<w<<" "<<offset<<" "<<trit<<"\n";
    }
}
