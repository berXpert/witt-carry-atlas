// Pull the linear row back from a stopped division to the fifteen-unit input.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <tuple>

using Poly=std::array<int,20>;
int mod(int x){return (x%3+3)%3;}
long long power(int j){
    long long p=1;
    for(int i=0;i<j;i++)p*=3;
    return p;
}
int main(){
    std::string w;
    int s,g,d;
    std::map<std::tuple<int,int,int>,long long> counts;
    while(std::cin>>w && w!="delay"){
        std::cin>>s>>g>>d;
        assert(w.size()==41 && w[0]=='1' && d>=0 && d<=13 && (g==1 || !d));
        int l=3-s, v=s, digit[41],z[21]{};
        for(int i=0;i<41;i++)digit[i]=s*(w[i]-48)%3;
        for(int i=1;i<=20;i++)z[i]=v=mod(v-digit[2*i-1]);
        bool wide=mod(1+digit[14]*z[7])==0;
        int cap=power(19-d), cut=cap;
        // Coefficients of the undivided row in increasing Frobenius powers.
        Poly x=g==1?Poly{1,l,2,mod(2*l),1,l}:Poly{2};
        Poly y=g==1?Poly{l,1,0,2,0,2}:Poly{mod(2*l),2,0,1,0,1};
        for(int j=0;j<d;j++){
            int a=mod(digit[39-2*j]*l*(1+digit[40-2*j]*z[20-j]));
            for(auto *u:{&x,&y})for(int &c:*u)c=c*a%3;
        }
        auto first=[](const Poly& a){return std::find_if(a.begin(),a.end(),[](int c){return c;})-a.begin();};
        auto restrict_cut=[&](long long n,int j){
            for(int h=0;h<j && n<cut;h++)n*=3;
            if(n<cut)cut=n;
        };
        for(int i=20;i>7;i--){
            restrict_cut(729*power(i-8),first(x));
            restrict_cut(2187*power(i-8),first(y));
            int p=digit[2*i-1],q=digit[2*i],v=z[i];
            assert(x.back()==0 && y.back()==0);
            for(int k=19;k>=0;k--){
                int a=x[k],b=k?y[k-1]:0;
                x[k]=mod((k?x[k-1]:0)+p*l*(1+q*v)*a+p*l*b);
                y[k]=mod(q*v*a+b);
            }
            if(20-i<d){
                int h=p*l*((20-i)%2?-1:1);
                for(int j=20-i+1;j<d;j++)
                    h=mod(h*digit[39-2*j]*l*(1+digit[40-2*j]*z[20-j]));
                x[0]=mod(x[0]+h*(-l+q*p*l));
                y[0]=mod(y[0]+h*q);
            }
        }
        restrict_cut(wide?729:410,first(x));
        restrict_cut(729,first(y));
        assert(2*cut<cap);
        bool tied=(wide?729LL:410LL)*power(first(x))==cut;
        int end=tied?cut:2*cut;
        bool reaches=1230LL*power(first(y))<end;
        counts[{d,cut,reaches}]++;
        if(reaches){
            int h=first(y);
            assert(cut==729*power(h) && first(x)>h);
            if(mod((1+digit[14]*z[7])*x[h+1]+y[h])==0)continue;
        }
        if(w.substr(0,15)=="122221211221121" || w.substr(0,15)=="122211211221121" || reaches){
            std::cout<<w<<" "<<s<<" "<<g<<" "<<d<<" "<<cut<<" ";
            for(int c:x)std::cout<<c;
            std::cout<<" ";
            for(int c:y)std::cout<<c;
            std::cout<<" "<<end<<"\n";
        }
    }
    for(auto [key,n]:counts){
        auto [depth,cut,reaches]=key;
        std::cerr<<depth<<" "<<cut<<" "<<reaches<<" "<<n<<"\n";
    }
}
