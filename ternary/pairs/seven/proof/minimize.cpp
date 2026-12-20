#include <bits/stdc++.h>
using namespace std;
int main(){
 ifstream f("fastgraph243.txt");vector<array<int,4>> rows;array<int,4>a;
 while(f>>a[0]>>a[1]>>a[2]>>a[3])rows.push_back(a);
 vector<int> old,cur;for(auto& x:rows)old.push_back(x[0]);cur.resize(rows.size());
 for(int it=1;;it++){
   unordered_map<uint64_t,int> seen;
   vector<array<int,4>> r;
   for(int j=0;j<(int)rows.size();j++){
      auto x=rows[j];uint64_t k=x[0];
      for(int i=1;i<=3;i++){x[i]=old[x[i]];assert(x[i]<65536);k=65536*k+x[i];}
      auto [t,added]=seen.emplace(k,r.size());if(added)r.push_back(x);cur[j]=t->second;
   }
   cout<<it<<" "<<r.size()<<"\n";
   if(old==cur){
    ofstream o("small.txt");
    o<<cur.back()<<"\n";for(auto& x:r)o<<x[0]<<" "<<x[1]<<" "<<x[2]<<" "<<x[3]<<"\n";
    break;
   }
   old.swap(cur);
 }
}
