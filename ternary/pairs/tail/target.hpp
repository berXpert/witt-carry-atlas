#define EX 6
#define main pre_main
#include "refine.cpp"
#undef main
const int N=1368;
int root,A[N][4],sat;
vector<pair<int,int>> pred[N];
using B=array<int,L>;
B limit[N],mind[3];
constexpr int inf=K+1;
int bound(int b,int j,int e,int d){
    if(e>K)return inf;
    int y=inf;
    for(int i=1;i*e<y;i++){
        int k=first[b][j][i]; if(k<=K)y=min(y,i*e+(k-i)*d);
    }
    return y;
}
// Bounds for the error in each row relative to the stationary template.
B transfer(B E,int b,int d,int d2){
    B r{};r[0]=inf;int e=max(E[1],min(d,d2));
    for(int j=1;j<L;j++){
        int z=j==L-1?inf:E[j+1];
        if(b)z=min({z,d*(cost[b][j]+1),p3(j)*d2});
        else z=min(z,e+(p3(j)-1)*min(d,d2));
        r[j]=z;
    }
    return r;
}
void setup(){
    init();init_req();
    ifstream is("proof/automaton.txt");is>>root;
    for(int i=0;i<N;i++){
        for(int j=0;j<4;j++)is>>A[i][j];
        for(int b=0;b<3;b++)pred[A[i][b+1]].emplace_back(i,b);
        limit[i].fill(inf);
    }
    sat=root;for(int i=0;i<2000;i++)sat=A[sat][1];
    assert(is && sat==1358 && root==1367);
    for(int j=1;j<L;j++)limit[root][j]=min({inf,cost[1][j]+1,p3(j)}); 
    bool changed=true;
    while(changed){changed=false;
        for(int i=0;i<N;i++)for(int b=0;b<3;b++){
            int x=A[i][b+1];auto e=transfer(limit[i],b,A[i][0],A[x][0]);
            for(int j=1;j<L;j++)if(e[j]<limit[x][j]){limit[x][j]=e[j];changed=true;}
        }
    }
}
vector<int> letters,st;
long long fail[251],good[251],solved,front[251];
int maxdepth;
// Compare with the stationary template after any initial zeros.
// Letters are in reverse order. True certifies exclusion.
int low,high;
bool test(int x){
    int l=letters.size(),d=A[x][0];auto e=limit[x];int m=0;
    while(l&&letters[l-1]==0){
        int d2=A[st[--l]][0];
        e=transfer(e,0,d,d2);d=d2;
    }
    if(!l)return false;
    int a=sat;
    B costs;costs.fill(inf);
    for(int j=1;j<L;j++)costs[j]=min(inf,p3(j)*d);
    for(int i=l-1;i>=0;i--){
        int b=letters[i];
        B r,cc;cc.fill(inf);
        int h=A[a][0],lo=d*h;
        int v=min(lo,e[0]);
        for(int j=0;j<L;j++){
          r[j]=min((j==L-1)?inf:e[j+1],bound(b,j,e[0],v));
          if(j>0){
            cc[j]=min((j==L-1)?inf:costs[j+1],(cost[b][j]+1)*lo);
            if(!b)cc[j]=min(cc[j],p3(j)*lo);
          }
        }
        a=A[a][1+b];
        int t=A[a][0]*d;
        if(d<244&&t<r[0]&&r[0]<=K&&A[a][0]%3&&A[a][0]<244){
            for(int j=1;j<L;j++)r[j]=min(r[j],cc[j]+r[0]-t);
            r[0]=inf;
        }
        costs=cc;e=r;
    }
    low=d;high=A[a][0];
    if(d==244){return e[0]>K;}
    int t=d*A[a][0];
    if(A[a][0]<=243)return t!=K&&e[0]>min(t,K);
    return d>1&&e[0]>K;
}
