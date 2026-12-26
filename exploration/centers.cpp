// Meet in the middle on transfer rows, truncated through degree J.
#include <cstdint>
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
constexpr int J=12;
using Poly=array<int,J+1>;
struct Node { uint64_t key; unsigned word; bool right; };
vector<Node> bucket[6];
string best[2*J];
void walk(int len,int b,int m,Poly u,Poly v,unsigned w,bool right){
    if(!len){
        assert(u[0]==1 && (v[0]+m)%3==0);
        uint64_t key=0;
        for(int j=1;j<=J;j++)key=key*16+4*((v[j]+m*u[j])%3)+u[j];
        bucket[2*m+b-1].push_back({key,w,right});return;
    }
    int old=right?(m+b)%3:m;
    for(int h=1;h<=(old?2:1);h++)for(int t=1;t<=2;t++){
        Poly x=u,y=v;
        if(right){
            for(int j=0;j<=J;j++)y[j]=(v[j]+(3-b)*u[j])%3;
            for(int j=J;j>=1;j--){
                x[j]=(u[j]+h*old*y[j-1])%3;
                y[j]=(y[j]+(3-t)*y[j-1])%3;
            }
        }else{
            for(int j=1;j<=J;j++){
                y[j]=(v[j]+b*y[j-1])%3;
                x[j]=(u[j]+(6-h*old)*y[j-1])%3;
            }
            for(int j=0;j<=J;j++)y[j]=(y[j]+t*x[j])%3;
        }
        walk(len-1,t,right?old:(m+3-t)%3,x,y,4*w+2*(h-1)+t-1,right);
    }
}
string digits(unsigned w,int n){
    string s;
    while(n--){s+=char('1'+(w&1));w>>=1;}
    reverse(s.begin(),s.end());return s;
}
void scan(vector<Node>& a,int lo,int hi,int j,int l,int r){
    if(hi-lo<2||j==2*J)return;
    int prev[2]={-1,-1};
    for(int i=lo;i<hi;){
        int e=i+1,shift=4*J-2*j-2;
        while(e<hi && (a[i].key>>shift)==(a[e].key>>shift))e++;
        if(best[j].empty()){
            for(int k=i;k<e;k++){
                int z=prev[!a[k].right];
                if(z<0)continue;
                unsigned L=a[k].right?a[z].word:a[k].word;
                unsigned R=a[k].right?a[k].word:a[z].word;
                string s=digits(L,2*l+2),t=digits(R,2*r+1);
                for(int p=2*r;p>0;p-=2){s+=t[p-1];s+=t[p-2];}
                best[j]=s;
                cout<<j/2+1<<" "<<1+j%2<<" "<<s.size()<<" "<<s<<endl;break;
            }
            for(int k=i;k<e;k++)prev[a[k].right]=k;
        }
        if(e-i>1)scan(a,i,e,j+1,l,r);
        i=e;
    }
}
int main(int argc,char**argv){
    int limit=argc>1?stoi(argv[1]):20;
    assert(limit>=2&&limit<=26);
    for(int k=2;k<=limit;k++){
        int l=k/2,r=k-1-l;
        for(auto& a:bucket)a.clear();
        for(int b:{1,2}){
            walk(l,b,(4-b)%3,{1},{b-1},b-1,false);
            walk(r,b,0,{1},{0},b-1,true);
        }
        for(auto& a:bucket){
            sort(a.begin(),a.end(),[](Node x,Node y){return x.key<y.key||(x.key==y.key&&x.word<y.word);});
            scan(a,0,a.size(),0,l,r);
        }
    }
}
