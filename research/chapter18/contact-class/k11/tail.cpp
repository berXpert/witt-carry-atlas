// Pair arithmetic from K6. Read the full positive K6 chain once.
#include "pair.hpp"
#include <algorithm>
#include <fstream>
#include <future>
#include <map>
#include <set>
struct Test {string w; int r,c,need;};
using Rows=vector<string>;
using Counts=pair<long long,long long>;

Counts check(const Rows &data, const vector<Test> &tests) {
    int index=0;
    for(char d:tests.front().w.substr(0,9)) index=2*index+d-'1';
    Rows states;
    set<string> seen;
    for(const auto& row:data){
        string key=row.substr(648*index,648);
        if(!seen.insert(key).second)continue;
        Row a(324),b(324);
        for(int i=0;i<324;i++){a[i]=key[i];b[i]=key[i+324];}
        step(a,b,81,tests.front().w[9]-48,tests.front().w[10]-48,243);
        states.push_back(string(a.begin(),a.end())+string(b.begin(),b.end()));
    }
    Counts counts{};
    for(auto &t:tests){
        seen.clear();
        int h=243+t.need;
        for(const string &state:states){
            if(!seen.insert(state.substr(0,h)+state.substr(486,h)).second)continue;
            ++counts.first;
            Row a(state.begin(),state.begin()+486),b(state.begin()+486,state.end());
            int x=a[0],s=b[0],m=243,n=t.r+1;
            for(int j=11;j<23;j+=2){
                int p=t.w[j]-48,q=t.w[j+1]-48;
                s=(s+3-p)%3;
                if(m<=2187){
                    step(a,b,m,p,q,min(n,3*m));
                }else{
                    if(a.size()>n){
                        a.resize(m+n); b.resize(m+n);
                        a.erase(a.begin(),a.begin()+m);
                        b.erase(b.begin(),b.begin()+m);
                    }
                    for(int i=n-1;i>=0;--i){
                        int v=p*x*(1+q*s)*a[i]+q*s*b[i],u=0;
                        if(i%3==0){
                            v+=a[i/3];
                            u=b[i/3]+p*x*a[i/3];
                        }
                        a[i]=v%3;b[i]=u%3;
                    }
                }
                m*=3;
            }
            assert(s && m==177147 && a.size()==n);
            for(int i=0;i<n;i++){
                int v=2*x*a[i]+s*b[i];
                if(i%3==0)v+=s*a[i/3]+x*b[i/3];
                if(v%3!=(i==t.r?t.c:0)){
                    cerr<<t.w<<" "<<i<<" "<<v%3<<" expected "<<t.r<<" "<<t.c<<endl;
                    abort();
                }
            }
            counts.second+=n;
        }
    }
    return counts;
}
int main(int argc,char **argv){
    ifstream f(argv[1],ios::binary);
    f.seekg(512*648);
    Rows data(319,string(512*648,0));
    for(auto& s:data){f.read(s.data(),s.size());assert(f);}
    assert(f.peek()==EOF);
    map<string,vector<Test>> groups;
    Test t;
    while(cin>>t.w>>t.r>>t.c>>t.need){
        assert(t.w.size()==23 && t.need<=243 && t.r>=729 && t.c);
        groups[t.w.substr(0,11)].push_back(t);
    }
    vector<future<Counts>> jobs;
    Counts total{};
    auto flush=[&](){
        for(auto& job:jobs){auto c=job.get();total.first+=c.first;total.second+=c.second;}
        jobs.clear();
    };
    for(auto &g:groups){
        jobs.push_back(async(launch::async,check,cref(data),cref(g.second)));
        if(jobs.size()==6)flush();
    }
    flush();
    cout<<"prefixes "<<groups.size()<<" representatives "<<total.first<<" trits "<<total.second<<endl;
}
