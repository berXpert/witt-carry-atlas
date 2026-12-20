#define main prior
#include "direct.cpp"
#undef main
map<string,map<int,int>> stats;
int main(){
 init();init_req();trie.emplace_back();
 vector<pair<string,int>> inputs;
 string s;int m;
 while(cin>>s>>m){
    if(m&1)request(s,2,1,true);
    inputs.emplace_back(s,m);
 }
 compute();
 long long total=0;
 for(auto [s,m]:inputs){
    int bound=m&1?max(2,request(s,2,1,true))+1:2;
    for(int k=0;k<bound;k++)for(int b:{1,2}){
       if(!(m&(k>=2?1:k==1?b==1?2:8:b==1?4:48)))continue;
       auto w=char(48+b)+string(k,'0')+s;string key;int l=0;
       for(char c:w+"0"){if(c=='0'){if(l)key+=to_string(l);l=0;}else l++;}
       stats[key][bound]++;
       total++;cout<<w<<"\n";
    }
 }
 for(auto [k,v]:stats){
   int sum=0;for(auto [n,m]:v)sum+=m;cerr<<k<<" "<<sum<<" "<<v.rbegin()->first<<endl;
 }
 cerr<<"total "<<total<<endl;
}
