// Sparse pair lists followed by progressive ghost comparisons.
#define WITT_COMPARE_NO_MAIN
#include "../contact14/compare.cpp"
using Slots = std::array<int,12>;
std::vector<Entry> rows;
int ties=0;
void search(std::string &word, Slots A, Slots B, int n) {
    int x=A[0],s=B[0];
    if(n==12){
        if(!s)return;
        ++ties;
        int next=0;
        for(int i=n-1;i>=0;--i){
            int f=i ? (s*B[i]+x*A[i])%3 : 0;
            if((s*A[i]+s*x*f+next)%3)return;
            next=f;
        }
        rows.push_back({word,s});
        return;
    }
    for(int a:{1,2}){
        Slots Y{};
        int z=Y[0]=(s+3-a)%3;
        for(int i=1;i<n;++i)Y[i]=(B[i]+a*x*A[i])%3;
        for(int b:{1,2}){
            Slots X{};
            X[0]=x;
            for(int i=1;i<=n;++i)
                X[i]=(A[i]+a*x*A[i-1]+b*z*Y[i-1])%3;
            X[1]=(X[1]+b*z*z)%3;
            word[2*n-1]='0'+a;
            word[2*n]='0'+b;
            search(word,X,Y,n+1);
        }
    }
}
int main(){
    for(int c:{1,2}){
        std::string w(23,'0');
        w[0]='0'+c;
        search(w,Slots{3-c},Slots{c},1);
    }
    std::cerr<<"ties "<<ties<<" silent "<<rows.size()<<std::endl;
    pass(rows,11,243,729);
    pass(rows,13,729,2187);
    pass(rows,15,2187,6561);
    pass(rows,17,6561,19683);
    std::map<int,int> counts;
    for(const auto &v:rows){
        std::cout<<v.w<<" "<<v.s<<" "<<v.r<<" "<<v.h<<"\n";
        counts[v.r]++;
    }
    for(auto [r,n]:counts) std::cerr<<r<<" "<<n<<"\n";
    return counts.count(-1);
}
