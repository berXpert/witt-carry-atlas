#include <walk.hpp>
using Children=array<State,3>;
set<int> passed;
int tests=0;
bool terminal(int i,int b) {
    int j=g[i][2];
    return b==0 && g[j][0]==8 && g[j][1]>=24;
}
void inspect(Req& q,const State&,const State& zero,int d,int x,int) {
    assert(d==8 && x==8);
    auto p=make_unique<Children>(),n=make_unique<Children>(),
         r=make_unique<Children>(),w=make_unique<Children>(),u=make_unique<Children>(),
         v=make_unique<Children>(),z=make_unique<Children>();
    children(zero,8,p->data());
    for(int c:{1,2}) {
        assert(order((*p)[c][0])==16);
        children((*p)[c],16,n->data());
        Req pr{};
        for(int i:{1,2}) {
            int y=order((*n)[i][0]);
            if(y!=32) {assert(y>32);pr[0]=max(16,pr[0]);pr[1]=max(32,pr[1]);continue;}
            children((*n)[i],32,r->data());
            Req nr{};
            for(int a:{1,2}) {
                assert(order((*r)[a][0])==48);
                children((*r)[a],48,w->data());
                assert(order((*w)[0][0])==48);
                children((*w)[0],48,u->data());
                int cap=288;
                for(int b:{1,2}) {
                    assert(order((*u)[b][0])==96);
                    children((*u)[b],96,v->data());
                    if(order((*v)[b][0])!=288) continue;
                    children((*v)[b],288,z->data());
                    int t=order((*z)[0][0]);
                    if(t>K) abort();
                    passed.insert(t);
                    cap=max(cap,t);
                    ++tests;
                }
                Req rr{};
                assert(cap<=312);
                rr[0]=cap-240;
                rr[1]=cap-192;
                require(nr,rr,a,32,48,48);
                nr[0]=max(nr[0],max(32,cap-96-8*32));
                Req yr{};
                yr[0]=max(8,cap-96-26*8);
                require(q,yr,0,8,12,8);
            }
            require(pr,nr,i,16,32,32);
        }
        Req yr{};
        require(yr,pr,c,8,24,16);
        require(q,yr,0,8,12,8);
    }
}
int main(){
    traverse();
    cout<<"96 via 32 records "<<tests<<" rises";
    for(int t:passed) cout<<" "<<t;
    cout<<endl;
}
