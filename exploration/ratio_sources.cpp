// Screen 18/17 and 34/27 via unit ties and first-zero rises.
// Arguments: maximum source length, maximum first order, optional "rise".
// Use -fopenmp for parallel execution. Sort the output before comparing.
// Each reported word must still be checked by direct ghosts.
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <algorithm>
#include <array>
#include <sstream>

struct Screen {
    int depth, cap;
    bool onlyRise=false;
    std::array<U,32> p{1};
    Screen(int n,int k):depth(n),cap(k){
        for(int i=1;i<=n+2;++i)p[i]=3*p[i-1];
    }
    void visit(std::string w,const Rows& sums,Row a,int weight,int run,std::ostream &out) const{
        int i=w.size();
        int d=std::find_if(a.begin(),a.end(),[](U x){return x!=0;})-a.begin();
        int target=(d%6==0?17*d/6:cap+1),alt=(d%34==0?81*d/34:cap+1);
        bool test=run && !onlyRise && std::min(target,alt)<=cap;
        if(!test && i+1>=depth)return;
        Row sq=product(a,a,9);
        Row cube=product(sq,a,9);
        Row zero(cap+1);
        U q=p[i+2];
        for(int k=1;k<=cap;k++){
            U v=sums[i+1][k]+p[i+1]*cube[k]+3*q-(U(k)==q);
            assert(v%q==0);
            zero[k]=(3-v/q%3)%3;
        }
        if(run && i+2<=depth && d<=cap && (d%12==0||d%68==0)){
            int x=std::find_if(zero.begin(),zero.end(),[](U a){return a!=0;})-zero.begin();
            if(2*x<=cap && (12*x==17*d || 68*x==81*d))
                for(char digit:std::string("12"))out<<w<<"0"<<digit<<" "<<2*x<<" "<<3*d<<"\n";
        }
        for(int b=0;b<3;b++){
            if(i+1>=depth && !b)continue;
            int wt=!b?weight:(!run||run%2?2*weight:3*weight/2);
            bool descend=i+1<depth-int(onlyRise) && 81*wt<=34*cap;
            if(!descend && !(b && test))continue;
            Row child=zero;
            if(b)for(int k=d;k<=cap;k++)child[k]=(zero[k]+2*a[k]+(3-b)*sq[k])%3;
            auto next=w+char(48+b);
            if(b && test){
                int j=std::find_if(child.begin(),child.end(),[](U x){return x!=0;})-child.begin();
                if(j<=cap && (j==target||j==alt))out<<next<<" "<<j<<" "<<3*d<<"\n";
            }
            if(!descend)continue;
            Rows z=sums;
            Row t=a;
            t[0]=b;
            for(int j=i+1;j<=depth;j++){
                U mod=p[j-i+1];
                t=product(product(t,t,mod),t,mod);
                if(j>i+1)for(int k=1;k<=cap;++k)z[j][k]+=p[i+1]*t[k];
            }
            if(i==4){
                #pragma omp task firstprivate(next,z,child,wt,b,run)
                {
                    std::ostringstream local;
                    visit(next,z,std::move(child),wt,b?run+1:0,local);
                    #pragma omp critical
                    std::cout<<local.str()<<std::flush;
                }
            }else visit(next,z,std::move(child),wt,b?run+1:0,out);
        }
    }
};
int main(int argc,char**argv){
    if(argc!=3 && !(argc==4&&std::string(argv[3])=="rise"))return 2;
    int n=std::stoi(argv[1]),cap=std::stoi(argv[2]);
    if(n<5||n>22||cap<1||cap>65535)return 2;
    Screen scan(n,cap);scan.onlyRise=(argc==4);
    Rows sums(n+1,Row(cap+1));
    Row a(cap+1),t(cap+1);t[0]=t[1]=1;
    for(int j=0;j<=n;j++){
        U mod=scan.p[j+2];
        t=product(product(t,t,mod),t,mod);
        sums[j]=t;
    }
    a[1]=2;if(cap>1)a[2]=2;
    std::ostringstream early;
    #pragma omp parallel
    {
        #pragma omp single
        scan.visit("",sums,a,1,0,early);
    }
    std::cout<<early.str();
}
