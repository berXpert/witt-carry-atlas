// Read the suffixes from growth_reverse in ternary/pairs/seven.
// Each terminal node stores 9Q/2. The test requires a gap of at least 3.
#define WITT_GROWTH_DRIVER
#include "../ternary/pairs/seven/runfast.cpp"
vector<int> need;
long long trials,visited;
int gapmin=1<<20;
string closest;
void check(int i,int d,int r){
    if(d>need[i]-3){cerr<<"check failed "<<d<<" > "<<need[i]-3<<" "<<r<<" "<<w<<"\n";abort();}
    if(need[i]-d<gapmin){gapmin=need[i]-d;closest=string(r,'0')+w;}
    trials++;
}
// First pass from the fixed point. Pull the precision request backward
// to get a sufficient number of initial zeros for each suffix.
int stationary_walk(const State&a,int i){
    ++visited;
    Jet z;
    for(int j=0;j<L;j++){
       int h=trie[i].req[j],p=1;
       while(p<=h&&!a[j][p])p++;
       z.row[j]=p;
    }
    z.d=max(z.row[0],trie[i].d);
    int r=0;
    if(trie[i].key>=0){
        r=cutoff(z.d,1,true,0);
        check(i,z.d,r);trie[i].key=r;
    }
    hist.push_back(z);
    State t[3];advance3(a,i,-1,t);
    for(int b=0;b<3;b++)if(int j=trie[i].go[b]){
        w+=char(48+b);r=max(r,stationary_walk(t[b],j));w.pop_back();
    }
    hist.pop_back();
    return trie[i].limit=r;
}
// Second pass only for shorter leading gaps. A whole subtree can be
// skipped once all its leaf thresholds have been reached.
void finite_walk(const State&a,int i,int r){
    if(r>=trie[i].limit)return;
    ++visited;
    if(r<trie[i].key)check(i,order(a[0]),r);
    State t[3];advance3(a,i,r,t);
    for(int b=0;b<3;b++)if(int j=trie[i].go[b];j&&trie[j].limit>r){
       w+=char(48+b);finite_walk(t[b],j,r);w.pop_back();
    }
}
int main(){
    init();init_req();trie.emplace_back();
    string t;int n=0,h;
    while(cin>>t>>h){
       assert(h<=K && h>0 && t.find_first_not_of("012")==string::npos);
       int j=put(t);assert(trie[j].key==-1);trie[j].key=0;n++;
       need.resize(trie.size());need[j]=h;
    }
    assert(cin.eof() && n>0);
    ifstream data("automaton.txt");int root;data>>root;for(auto &v:graph)for(auto &j:v)data>>j;
    assert(data&&root==1367&&graph[1358][1]==1358);prepare(0,root,1358);
    int mx=stationary_walk(stationary(1),0);cerr<<"words "<<n<<" nodes "<<trie.size()<<" leading bound "<<mx<<endl;
    State a=start();
    for(int r=0;r<mx;r++){
        finite_walk(a,0,r);State next[3];children(a,1,next);a=next[0];
        if(r%10==0)cerr<<r<<" "<<visited<<" "<<trials<<endl;
    }
    cerr<<"done "<<visited<<" "<<trials<<" gap "<<gapmin<<" word "<<closest<<endl;
}
