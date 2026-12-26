// Compile with g++ -O3 -std=c++17. Argument is a file of 12- or 14-digit seeds.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Poly=vector<int>;
using Row=vector<unsigned short>; // offset i and value v=1,2 encoded by 2*i+v-1
struct Word { string w; int b; Row row; };
vector<Word> words;
int D, H;

Poly mul(const Poly &a,const Poly &b,int h){
    Poly z(h);
    vector<pair<int,int>> js;
    for(int j=0;j<h;j++)if(b[j])js.emplace_back(j,b[j]);
    for(int i=0;i<h;i++)if(a[i]){
        for(auto [j,x]:js){
            if(i+j>=h)break;
            z[i+j]+=a[i]*x;
        }
    }
    for(int &x:z)x%=3;
    return z;
}

// Inputs are normalized by t^d and t^(2d). Perform three two-unit steps.
void step(string w,int d,const Poly &a,const Poly &b){
    int h=int(a.size()), n=d+h;
    if(d==D){
        assert(h==H && h<=32768);
        int r=w[3]-'0';
        for(size_t i=4;i<w.size();i+=2)r=(r+3-(w[i]-'0'))%3;
        Row row;
        for(int i=0;i<h;i++)if(a[i])row.push_back(2*i+a[i]-1);
        row.shrink_to_fit();
        words.push_back({w,r,move(row)});
        return;
    }
    Poly a3(n);
    for(int i=0;3*i<n;i++)a3[3*i]=a[i];
    auto a2=mul(a,a,h), a4=mul(a3,a,h), a5=mul(a4,a,max(0,h-d));
    for(int u:{1,2}){
        Poly x(h),x3(n);
        for(int i=0;i<h;i++){
            x[i]=(b[i]+(3-u)*a2[i])%3;
            if(3*i<n)x3[3*i]=x[i];
        }
        auto x2=mul(x,x,h), x4=mul(x3,x,max(0,h-d));
        for(int v:{1,2}){
            Poly s=a3,t=x3;
            for(int i=0;i<h;i++)s[d+i]=(s[d+i]+u*a4[i]+(3-v)*x2[i])%3;
            for(int i=0;i<h-d;i++){
                s[2*d+i]=(s[2*d+i]+a5[i])%3;
                t[2*d+i]=(t[2*d+i]+v*x4[i])%3;
            }
            step(w+char('0'+u)+char('0'+v),3*d,s,t);
        }
    }
}

int degree(const Row &a,size_t i){return i==a.size()?D+H:D+a[i]/2;}
int first(const Row &a,const Row &b){
    size_t i=mismatch(a.begin(),a.end(),b.begin(),b.end()).first-a.begin();
    return min(degree(a,i),degree(b,i));
}
struct Pair {
    string a,b;
    array<int,4> k,val;
    bool operator<(const Pair &p) const {return tie(a,b)<tie(p.a,p.b);}
};
using Hash=unsigned long long;
// Four disjoint index classes. Only equality is needed for the forward filter.
int part(int k){return ((k-D)/5)%4;}
vector<Pair> close(int cutoff){
    vector<array<Hash,4>> keys(words.size());
    for(size_t i=0;i<words.size();i++)for(int x:words[i].row){
        int k=D+x/2;
        if(k>cutoff)break;
        auto &key=keys[i][part(k)];
        key=key*1000003+(x+1);
    }
    vector<Pair> out;
    for(int r=0;r<4;r++){
        unordered_multimap<Hash,int> groups;
        for(int i=0;i<int(words.size());i++){
            auto &a=words[i];
            auto [it,end]=groups.equal_range(keys[i][r]);
            for(;it!=end;it++){
                auto &b=words[it->second];
                if((a.b==0)==(b.b==0))continue;
                auto &x=a.row, &y=b.row;
                size_t f=0,g=0;
                int mask=0;
                bool swap=a.w>b.w;
                Pair p{min(a.w,b.w),max(a.w,b.w),{},{}};
                for(int j=0;j<4;j++){
                    while(f<x.size() && g<y.size() && x[f]==y[g]){f++;g++;}
                    int k=min(degree(x,f),degree(y,g));
                    assert(k<D+H); // fourth difference must be in the computed window
                    int dx=degree(x,f)==k?1+x[f++]%2:0;
                    int dy=degree(y,g)==k?1+y[g++]%2:0;
                    p.k[j]=k;
                    p.val[j]=(3+(swap?dy-dx:dx-dy))%3;
                    if(k<=cutoff)mask|=1<<part(k);
                }
                if(p.k[3]>cutoff && r==__builtin_ctz(15^mask))out.push_back(p);
            }
            groups.emplace(keys[i][r],i);
        }
    }
    sort(out.begin(),out.end());
    return out;
}

#ifndef ATLAS20_NO_MAIN
int main(int argc,char **argv){
    assert(argc==2);
    ifstream in(argv[1]);
    string w,a,b;
    set<string> seeds;
    while(in>>w>>a>>b){
        assert((w.size()==12||w.size()==14) && (w.substr(0,3)=="120" || w.substr(0,3)=="210"));
        assert(w.find_first_not_of("12",3)==string::npos && seeds.insert(w).second);
        int d=w.size()==12?648:1944;
        assert((!D||D==27*d) && int(a.size())==3*d && int(b.size())==4*d);
        D=27*d; H=15*d;
        Poly A(2*d),B(2*d);
        for(int i=0;i<2*d;i++){A[i]=a[i+d]-'0';B[i]=b[i+2*d]-'0';}
        step(w,d,A,B);
    }
    assert(!words.empty() && words.size()==size_t(1)<<(words[0].w.size()-2));
    // An exhausted sparse row has its next term at infinity, sorting last.
    sort(words.begin(),words.end(),[](const Word &a,const Word &b){
        auto [x,y]=mismatch(a.row.begin(),a.row.end(),b.row.begin(),b.row.end());
        if(x==a.row.end())return y==b.row.end() && a.w<b.w;
        return y==b.row.end() || *x<*y;
    });
    int K=0;
    vector<int> split(words.size());
    for(size_t i=1;i<words.size();i++){
        auto &x=words[i-1], &y=words[i];
        split[i]=first(x.row,y.row);
        if((x.b==0)!=(y.b==0))K=max(K,split[i]);
    }
    assert(K && K<D+H);
    cout<<"words "<<words.size()<<" first "<<K<<endl;
    auto pairs=close(K);
    ofstream out("four.txt");
    set<string> endpoints;
    map<int,int> lcp;
    int last[4]={};
    for(auto &p:pairs){
        out<<p.a<<" "<<p.b;
        for(int j=0;j<4;j++){
            last[j]=max(last[j],p.k[j]);
            out<<" "<<p.k[j]<<","<<p.val[j];
        }
        out<<"\n";
        endpoints.insert(p.a);endpoints.insert(p.b);
        lcp[mismatch(p.a.begin(),p.a.end(),p.b.begin()).first-p.a.begin()]++;
    }
    cout<<"pairs "<<pairs.size()<<" words "<<endpoints.size()<<"\n";
    for(auto [k,n]:lcp)cout<<"shared "<<k<<" pairs "<<n<<"\n";
    assert(last[0]==K);
    for(int k:last)cout<<"threshold "<<k<<"\n";
    for(int k:set<int>(last,last+4)){
        int count[5]={},distinct=1,same=0;
        for(auto &p:pairs)count[upper_bound(p.k.begin(),p.k.end(),k)-p.k.begin()]++;
        cout<<k<<" distances 1,2,3 "<<count[1]<<" "<<count[2]<<" "<<count[3]<<"\n";
        for(size_t i=1;i<words.size();i++){
            if(split[i]<=k){distinct++;continue;}
            auto &x=words[i-1], &y=words[i];
            if(x.b!=y.b && !same++)cout<<"opposite signs coincide "<<x.w<<" "<<y.w<<"\n";
        }
        cout<<"distinct "<<distinct<<"\n";
    }
}
#endif
