// Exact plus passes by meeting six positive slots five pairs from the end.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
struct T { unsigned a,b; }; // bits for 1 and 2
T times(int p,T x){return p==1?x:p==2?T{x.b,x.a}:T{};}
T add(T x,T y){
    unsigned u=~(x.a|x.b),v=~(y.a|y.b);
    return {(u&y.a)|(v&x.a)|(x.b&y.b),(u&y.b)|(v&x.b)|(x.a&y.a)};
}
T shift(T x,int c){return {(x.a<<1)|unsigned(2*(c==1)),(x.b<<1)|unsigned(2*(c==2))};}
struct Row {T x,y; int z;};
Row step(Row r,int p,int q){
    int w=(r.z+3-p)%3;
    T h=times(3-p,r.x), b=add(r.y,h);
    return {add(r.x,shift(add(h,times(q*w%3,b)),(p+3-q*(w!=0))%3)),b,w};
}
int trits[4096];
int pack(T t){return trits[((t.a>>1)&63)|((t.b&126)<<5)];}
int key(Row r){return (r.z*729+pack(r.x))*729+pack(r.y);}
struct Job {unsigned short bits; unsigned char last,mult;};
vector<vector<Job>> jobs(1594323);
struct Low {int x[7],y[7],z;};
int index6(Low r){
    int k=r.z;
    for(int i=6;i;i--)k=3*k+r.x[i];
    for(int i=6;i;i--)k=3*k+r.y[i];
    return k;
}
void undo(Low r,int n,int last,int bits,int mult){
    if(!n){jobs[index6(r)].push_back({(unsigned short)bits,(unsigned char)last,(unsigned char)mult});return;}
    for(int p:{1,2})for(int q=1;q<=(r.z?2:1);q++){
        Low a{};
        a.z=(r.z+p)%3;
        for(int i=1;i<=6;i++){
            a.x[i]=(12+r.x[i]+(i==1?-p+q*r.z*r.z:p*a.x[i-1]-q*r.z*r.y[i-1]))%3;
            a.y[i]=(r.y[i]+p*a.x[i])%3;
        }
        undo(a,n-1,last,4*bits+2*(p-1)+q-1,mult*(r.z?1:2));
    }
}
void init(){
    for(int k=0;k<729;k++){
        T t{};
        for(int i=1,m=k;i<=6;i++,m/=3){
            t.a|=(m%3==1)<<i;t.b|=(m%3==2)<<i;
        }
        trits[(t.a>>1)|(t.b<<5)]=k;
        for(int p:{1,2})for(int z=0;z<3;z++)if(z!=p)for(int y=0;y<3;y++){
            Low r{}; r.z=z;
            for(int i=1,m=k;i<=6;i++,m/=3){
                r.x[i]=m%3;r.y[i]=i==1?y:p*r.x[i]%3;
            }
            int s=(p+3-z)%3,v=(s*(y+6-p*r.x[1]))%3;
            if((2*s*(v-s*p)+v-2*r.x[1])%3)undo(r,5,p,0,1);
        }
    }
}
uint64_t total[22],pass[22];
void walk(Row r,int n,uint64_t mult){
    if(n>=14){
        total[n+5]+=mult;
        for(auto j:jobs[key(r)]){
            Row a=r;
            for(int i=0;i<10;i+=2)a=step(a,1+((j.bits>>(i+1))&1),1+((j.bits>>i)&1));
            T b=times(j.last,a.x);
            if(!(((b.a^a.y.a)|(b.b^a.y.b))&~3u))pass[n+5]+=mult*j.mult;
        }
    }
    if(n==16)return;
    for(int p:{1,2}){
        if(p==r.z)walk(step(r,p,1),n+1,2*mult);
        else for(int q:{1,2})walk(step(r,p,q),n+1,mult);
    }
}
int main(){
    init(); walk({{},{},1},0,2);
    for(int n=19;n<=21;n++){
        assert(total[n]==(2ULL<<(2*(n-5))));
        cout<<n<<" "<<pass[n]<<endl;
    }
    assert(pass[19]==225112 && pass[20]==358484);
}
