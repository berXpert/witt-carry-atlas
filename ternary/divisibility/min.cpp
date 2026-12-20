#include<bits/stdc++.h>
using namespace std;
using Row=array<int,5>;
int main(int argc,char**argv){
 ifstream f(argv[1],ios::binary);assert(f);
 vector<Row> a;Row z;
 while(f.read((char*)&z,sizeof z))a.push_back(z);
 vector<int> prev(a.size()),cur(a.size());
 vector<Row> states;
 for(int it=0;;it++){
   map<Row,int> ids;states.clear();
   for(int i=0;i<a.size();i++){
      Row x=a[i];for(int k=2;k<5;k++)x[k]=prev[x[k]];
      auto [t,add]=ids.emplace(x,ids.size());if(add)states.push_back(x);cur[i]=t->second;
   }
   if(prev==cur)break;
   prev.swap(cur);
 }
 // Number in BFS order for comparison across different implementations.
 vector<int> ids(states.size(),-1),todo={cur.back()};ids[todo[0]]=0;
 for(int i=0;i<todo.size();i++){
    auto x=states[todo[i]];
    for(int j=2;j<=4;j++){int &p=ids[x[j]];if(p<0){p=todo.size();todo.push_back(x[j]);}x[j]=p;}
    for(int j=0;j<5;j++)cout<<x[j]<<(j==4?'\n':' ');
 }
 cerr<<argv[1]<<" raw "<<a.size()<<" compressed "<<states.size()<<" BFS "<<todo.size()<<endl;
}
