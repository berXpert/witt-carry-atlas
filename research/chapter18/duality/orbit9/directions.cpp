#include <array>
#include <iostream>
#include <vector>
#include <cassert>
#include <algorithm>
using namespace std;
int main(){
 int n;cin>>n;
 vector<array<int,9>> sets(n);
 for(auto& row:sets)for(int& x:row)cin>>x;
 vector<vector<int>> codes(1305,vector<int>(1032));
 for(int j=0;j<1032;j++){
    string s;cin>>s;assert(s.size()==1305);
    for(int i=0;i<1305;i++) codes[i][j]=s[i]-48;
 }
 vector<int> seen(19683,-1);
 int mx=0,free=0,planes=0,solids=0;
 for(int r=0;r<n;r++){
    int missing=9841;
    vector<int> row(1032);
    for(int w=0;w<4;w++)for(int i=14;i<258;i++){
        int first=i+1+(i==251||i==254);
        for(int j=first;j<258;j++)row[j]=0;
        for(int x:sets[r]){
            auto& a=codes[x]; int u=a[4*i+w];
            for(int j=first;j<258;j++)row[j]=3*row[j]+(3+u-a[4*j+w])%3;
        }
        for(int j=first;j<258;j++){
            int v=row[j];assert(v);
            if(seen[v]!=r){
                seen[v]=r;
                int y=0;
                for(int b=1;b<19683;b*=3)y+=b*((2*(v/b))%3);
                seen[y]=r;missing--;
            }
        }
    }
    if(missing>=4){
        auto add=[](int a,int b){
            int c=0;
            for(int i=1;i<19683;i*=3)c+=((a/i+b/i)%3)*i;
            return c;
        };
        vector<int> holes;
        for(int x=1;x<19683;x++)if(seen[x]!=r)holes.push_back(x);
        bool two=false,three=false;
        for(int u:holes)for(int v:holes){
            int w=add(u,v),h=add(u,add(v,v));
            if(!w||!h||seen[w]==r||seen[h]==r)continue;
            two=true;
            for(int k:holes){
                bool ok=true;
                for(int x:{u,v,w,h}){
                    int a=add(k,x),b=add(a,x);
                    if(!a||!b||seen[a]==r||seen[b]==r){ok=false;break;}
                }
                if(ok)three=true;
            }
        }
        planes+=two;solids+=three;
    }
    mx=max(mx,missing);free+=missing==0;
 }
 cout<<"supports "<<n<<" complete "<<free<<" most missing "<<mx<<" planes "<<planes<<" solids "<<solids<<"\n";
}
