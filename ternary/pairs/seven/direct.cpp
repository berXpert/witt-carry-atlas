#define EX 6
#include "rows.hpp"
const int inf=K+1;
int H(int n){return n==0?1:(n%2?2:4)*p3((n-1)/2);}
bool cancels(const string& w){
    if(w.size()%2)return false;
    int c=w[0]-48;
    for(int i=1;i<(int)w.size();i+=2)c-=w[i]-48;
    return c%3==0;
}
State stationary(int P0){
    State s{};
    for(int j=0;P0*p3(j)<=K;j++)s[j][P0*p3(j)]=S/p3(j);
    return s;
}
int order(const P& a){
    int i=1;while(i<=K&&!a[i])++i;return i;
}
struct Jet {int d;Req row;};
struct Node {int go[3]={};int limit=0;int key=-1; Req req{};int d=1;};
vector<Node> trie;
int put(const string&w){
    int i=0; for(char c:w){int b=c-48;
     if(!trie[i].go[b]){trie[i].go[b]=trie.size();trie.emplace_back();}
     i=trie[i].go[b];
    }return i;
}
// E_j = a_j - S U^(3^j)/3^j. Each extra zero raises the guaranteed orders.
int gap(Req q,int P0,int last){
    Req e{};
    for(int j=1;j<L;j++)e[j]=min(inf,P0*H(last+j)/H(last));
    for(int g=0;;g++){
        bool ok=true; for(int j=1;j<L;j++)if(e[j]<=q[j])ok=false;
        if(ok)return g;
        assert(g<400);
        int z=e[1];
        for(int j=1;j<L;j++){
            int a=j+1<L?e[j+1]:inf;
            e[j]=min(a,z+(p3(j)-1)*P0);
        }
    }
}
vector<Jet> hist;
string w;
// Lower precision by following the suffix in reverse. P0 is the nominal
// weight before the gap. exact means the input is known to have that order.
int cutoff(int d,int P0,bool exact,int last){
    if(exact)assert(d<=K);
    else if(d<=K)assert(d%P0==0 && K%(d/P0)!=0);
    int i=w.size();
    Req q{};q[0]=exact?min(d,K):K;
    for(--i;i>=0;i--){
        auto &z=hist[i];Req p{};p[0]=min(z.d,K);require(p,q,w[i]-48,z.d);
        if(exact && z.d<=K && (z.d/P0)%3){
            assert(z.d%P0==0);
            int extra=0;
            for(int j=1;j<L;j++)extra=max(extra,p[j]-z.row[j]);
            p[0]=min(p[0],z.d+extra);
        }
        q=p;
    }
    return gap(q,P0,last);
}
struct Case {string suffix; int last,P0;bool exact;int limit=-1;};
vector<vector<Case>> jobs;
void run(const State&a,int i,int P0){
    Jet z; for(int j=0;j<L;j++)z.row[j]=order(a[j]);z.d=z.row[0];
    if(trie[i].key>=0)for(auto &job:jobs[trie[i].key])
    {assert(z.d<=K); cerr<<"stationary "<<w<<" "<<z.d<<endl;
       job.limit=cutoff(z.d,P0,job.exact,job.last);}
    if(*max_element(trie[i].go,trie[i].go+3)){
        hist.push_back(z);State t[3]; children(a,z.d,t);
        for(int b=0;b<3;b++)if(int j=trie[i].go[b]){
            w+=char(48+b);run(t[b],j,P0);w.pop_back();
        }
        hist.pop_back();
    }
}
using Key=tuple<string,int,int,bool>;
map<Key,int> indices;
int request(string suffix,int P0,int last,bool exact){
    auto k=Key(suffix,P0,last,exact);
    if(!indices.count(k))indices[k]=-1;
    return indices[k];
}
void compute(){
    map<int,vector<pair<Key,int*>>> byP;
    for(auto &[k,v]:indices)if(v<0)byP[get<1>(k)].push_back({k,&v});
    for(auto &[P0,group]:byP){
        trie.assign(1,{});jobs.clear();
        for(auto &[k,v]:group){
            auto [s,p,l,e]=k;int i=put(s);
            if(trie[i].key<0){trie[i].key=jobs.size();jobs.emplace_back();}
            jobs[trie[i].key].push_back({s,l,p,e});
        }
        run(stationary(P0),0,P0);
        int mx=0;
        for(auto &js:jobs)for(auto &t:js){
            assert(t.limit>=0);indices[{t.suffix,P0,t.last,t.exact}]=t.limit;
            mx=max(mx,t.limit);
        }
        cerr<<"P "<<P0<<" size "<<group.size()<<" max "<<mx<<endl;
    }
}
