// Assign columns from right to left, up to a basis change of the output.
#include <iostream>
#include <vector>
#include <string>
#include <array>
#include <cassert>
using namespace std;
int r,lim,nodes[11],power[6]={1,3,9,27,81,243};
using Word = array<int,10>;
vector<Word> active[10];
int column[10],plus3[243][243],neg[243];
bool dfs(int i,int rank){
    nodes[i+1]++;
    if(i<0)return true;
    int used=0; bool forbidden[243]{};
    for(auto &w:active[i]){
        int s=0;
        for(int j=i+1;j<10;j++)if(w[j])
            s=plus3[s][w[j]==1?column[j]:neg[column[j]]];
        if(!forbidden[neg[s]]){
            forbidden[neg[s]]=true;
            if(++used==lim)return false;
        }
    }
    for(int x=0;x<power[rank]+(rank<r);x++){
        if(forbidden[x])continue;
        column[i]=x;
        if(dfs(i-1,rank+(x==power[rank])))return true;
    }
    return false;
}
int main(){
    cin>>r;
    assert(1<=r && r<=5);
    lim=power[r];
    for(int a=0;a<lim;a++){
        for(int b=0;b<lim;b++)
            for(int k=1;k<lim;k*=3)
                plus3[a][b]+=((a/k+b/k)%3)*k;
        neg[a]=plus3[a][a];
    }
    string s;
    while(cin>>s){
        Word w{};
        auto i=s.find('1');
        assert(s.size()==10 && i==s.find_first_not_of('0') && i<10);
        for(int j=0;j<10;j++)w[j]=s[j]-'0';
        active[i].push_back(w);
    }
    if(dfs(9,0)){
        for(auto x:column)cout<<x<<" ";
    }else cout<<"none ";
    cout<<"nodes";
    for(auto x:nodes)cout<<" "<<x;
    cout<<endl;
}
