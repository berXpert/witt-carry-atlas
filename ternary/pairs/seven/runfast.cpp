#define main prior
#include "direct.cpp"
#undef main
map<string,map<int,int>> results;
map<pair<string,int>,string> witness;
string shape();
void record(int d,int r){assert(d<=K); auto k=make_pair(shape(),d);auto x=string(r,48)+w;if(!witness.count(k)||x.size()<witness[k].size())witness[k]=x;}
string shape(){
    int k=0;string s;
    for(char c:w){if(c=='0'){if(k)s+=to_string(k);k=0;}else k++;}
    if(k)s+=to_string(k);return s;
}
// At a node keep the largest necessary leading-zero threshold among its leaves.
void advance3(const State&,int,int,State*);
int certify(const State&a,int i){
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
        results[shape()][z.d]++;
        record(z.d,r);
        trie[i].key=r;
    }
    if(*max_element(trie[i].go,trie[i].go+3)){
        hist.push_back(z);State t[3];advance3(a,i,-1,t);
        for(int b=0;b<3;b++)if(int j=trie[i].go[b]){
            w+=char(48+b);r=max(r,certify(t[b],j));w.pop_back();
        }
        hist.pop_back();
    }
    return trie[i].limit=r;
}

long long checks=0,nodes=0;
int graph[1368][4];
// Union of necessary degrees, using the lower bounds for response orders.
Req prepare(int i,int x,int y,int P0=1,int l=0){
 auto &u=trie[i];auto &q=u.req;
 u.d=max(P0*H(l),min(graph[x][0],graph[y][0]));
 if(u.key>=0)q[0]=K;
 q[0]=max(q[0],graph[y][0]==244?K:graph[y][0]); // all lower coefficients vanish
 for(int b=0;b<3;b++)if(int j=u.go[b]){
    auto h=prepare(j,graph[x][1+b],graph[y][1+b],b?P0:P0*H(l),b?l+1:0);
    require(q,h,b,u.d);
 }
 return q;
}
void advance3(const State&a,int i,int r,State*t){
 auto&u=trie[i];int d=u.d;
 const Req*qs[3]={};int stop=0;
 for(int b=0;b<3;b++)if(int j=u.go[b];j&&trie[j].limit>r){
   auto &v=trie[j];qs[b]=&v.req;
   for(int k=0;k<L;k++)if(int h=v.req[k]){
      if(k+1<L)memcpy(t[b][k].data(),a[k+1].data(),4*(h+1));
      else memset(t[b][k].data(),0,4*(h+1));
      stop=max(stop,h/(cost[b][k]+1));
   }
 }
 if(!stop)return;
 int up=u.req[0];
 while(d<=up&&!a[0][d])d++;
 if(d>up)return;
 P z,v,temp;int nn=0;int ix[K+1];
 for(int j=d;j<=up;j++){assert(a[0][j]%S==0);v[j]=z[j]=a[0][j]/S;if(z[j])ix[nn++]=j;}
 int hmax=up;
 int ends[K+2]={};
 for(int k=K/d;k>0;k--){
    int h=0;
    for(int b=0;b<3;b++)if(qs[b])for(int j=0;j<L;j++)if(f[b][j][k])h=max(h,(*qs[b])[j]);
    ends[k]=max(h,ends[k+1]-d);
 }
 for(int k=1;k*d<=K&&ends[k]>=k*d;k++){
    if(k>1){
        int e=ends[k];memset(temp.data()+k*d,0,(e-k*d+1)*4);
        for(int jj=0;jj<nn;jj++){int x=ix[jj];if(x+(k-1)*d>e)break;
           for(int y=(k-1)*d;y<=min(hmax,e-x);y++)temp[x+y]+=v[y]*z[x];
        }
        for(int y=k*d;y<=e;y++)v[y]=temp[y]%M;
        hmax=e;
    }
    for(int b=0;b<3;b++)if(qs[b])for(int j=0;j<L;j++)if(int c=f[b][j][k]){
        for(int x=k*d;x<=min(hmax,(*qs[b])[j]);x++)t[b][j][x]=mod(t[b][j][x]-c*v[x]);
    }
 }
}

void walk(const State&a,int i,int r){
    if(r>=trie[i].limit)return;
    ++nodes;

    if(r<trie[i].key){int d=order(a[0]);
       if(d==K){cerr<<"HIT "<<r<<" "<<w<<endl;exit(1);}
       checks++;
       results[shape()][d]++;
       record(d,r);
    }
    bool more=false;for(int j:trie[i].go)if(j&&trie[j].limit>r)more=true;
    if(more){
        State t[3];advance3(a,i,r,t);
        for(int b=0;b<3;b++)if(int j=trie[i].go[b]){
            w+=char(48+b);walk(t[b],j,r);w.pop_back();
        }
    }
}
#ifndef WITT_GROWTH_DRIVER
int main(){
    init();init_req();trie.emplace_back();
    string t;int n=0;
    while(cin>>t){
       int j=put(t);assert(trie[j].key==-1);trie[j].key=0;n++;
    }
    assert(n>0);

    ifstream data("automaton.txt");int root;data>>root;for(auto &v:graph)for(auto &j:v)data>>j;
    assert(data&&root==1367&&graph[1358][1]==1358);prepare(0,root,1358);
    int mx=certify(stationary(1),0);cerr<<"words "<<n<<" nodes "<<trie.size()<<" leading bound "<<mx<<endl;
    State a=start();
    for(int r=0;r<mx;r++){
        walk(a,0,r);State next[3];children(a,1,next);a=next[0];
        if(r<5||r%10==0)cerr<<r<<" "<<nodes<<" "<<checks<<endl;
    }
    for(auto &[s,m]:results){cout<<s<<" ";for(auto [d,c]:m)cout<<d<<":"<<c<<" ";cout<<endl;}
    for(auto [key,s]:witness)cerr<<"witness "<<key.first<<" "<<key.second<<" "<<s<<endl;
    cerr<<"done "<<nodes<<" "<<checks<<endl;
}
#endif
