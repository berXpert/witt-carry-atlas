#include "../depth/walk.hpp"

bool terminal(int i,int b) {
    return !b && g[i][0]==144 && g[i][1]==192;
}

set<int> depths;
void inspect(Req& q,const State& parent,const State& child,int d,int x,int b) {
    State z;
    shadow(parent,d,z);
    auto trit=[](const P& a,int j){assert(a[j]%S==0);return a[j]/S;};
    for(int a:{1,2}) {
        int k=0;
        for(; k<=99; ++k) {
            int c=k%3 ? 0 : trit(z[1],192+k/3);
            for(int j=0;3*j<=k;++j)
                c-=a*trit(parent[0],144+j)*trit(child[0],144+k-3*j);
            if(c%3) break;
        }
        depths.insert(576+k);
        if(k>99) {cerr<<"survivor "<<path<<"0"<<a<<3-a<<endl;abort();}
        q[0]=max(q[0],144+k);
        q[1]=max(q[1],max(192+k/3,144+k));
    }
}

int main(){
    traverse();
    cout<<"boundary depths";
    for(int d:depths)cout<<" "<<d;
    cout<<endl;
}
