#define WITT_COMPARE_NO_MAIN
#include "../contact14/compare.cpp"
int main(){
    std::string w;
    while(std::cin>>w){
        assert(w.size()>=17 && w.size()<=25 && w.size()%2 && w.find_first_not_of("12")==std::string::npos);
        assert(w.substr(w.size()-4)=="1222" || w.substr(w.size()-4)=="2111");
        int m=1;
        for(int i=1;i<int(w.size());i+=2)m*=3;
        int q=m/81, width=2*q;
        int pos=w.size()-8;
        auto t=compute(w.substr(0,pos),5*q+width-1,2);
        Pair p{Series(t[0].begin()+2*q,t[0].begin()+3*q+width),
               Series(t[1].begin()+4*q,t[1].end())};
        p=extend(p,q,w[pos]-48,w[pos+1]-48,width);
        int l=3*q;
        int a=w[pos+2]-48,b=w[pos+3]-48;
        auto Y=mul(p.A,p.A,l+width);
        for(int i=0;i<l+width;i++)Y[i]=(p.B[i]+(3-a)*Y[i])%3;
        p=extend(p,l,a,b,width);
        p.A.resize(5*l);
        p.B=cube(Y,5*l);
        auto V=mul(p.B,Y,l);
        for(int i=0;i<l;i++)p.B[4*l+i]=(p.B[4*l+i]+b*V[i])%3;
        int k=3*l,s=w.back()-48,x=p.A[0];
        auto &A=p.A,&B=p.B;
        for(auto &v:A)v=v*x%3;
        for(auto &v:B)v=v*s%3;
        x=x*(3-s)%3;
        assert(A[0]==1 && B[0]==1);
        A[0]=B[0]=0;
        auto u=mul(A,A,5*l),v=mul(A,B,5*l),z=mul(B,B,5*l);
        std::cout<<w;
        for(int r=0;r<2*l;r++){
            int i=k+r;
            int h=x*(B[i]-u[i]+v[i]+z[i]);
            if(r%3==0)h-=A[k+r/3];
            if(r%27==0)h+=A[k+r/27]+B[k+r/27];
            if(h%3){ std::cout<<" "<<r<<"/"<<((-x*h)%3+3)%3; }
        }
        std::cout<<std::endl;
    }
}
