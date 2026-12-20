// Build in ternary/pairs/seven. Reuse the 729-degree backward comparison.
#include "../ternary/pairs/seven/target.hpp"

map<string,int> suffixes;
long long visits=0, products=0, pending=0, exact=0, overflow=0;
int maxDepth=0, productGap=K+1;

// The current graph vertex precedes the digits stored in reverse in letters.
// Stop only at a proven exact product or at a leading-zero vertex.
void trace(int vertex,int boundary){
    ++visits;
    maxDepth=max(maxDepth,int(letters.size()));
    assert(letters.size()<450);
    if(A[vertex][0]==1){
        assert(vertex==root || vertex==sat);
        ++pending;
        string word;
        for(auto it=letters.rbegin();it!=letters.rend();++it)word+=char('0'+*it);
        auto [pos,added]=suffixes.emplace(word,boundary);
        if(!added)pos->second=min(pos->second,boundary);
        return;
    }
    if(test(vertex) && low<244 && high<244 && low*high<boundary){
        ++products;
        productGap=min(productGap,boundary-low*high);
        return;
    }
    assert(!pred[vertex].empty());
    for(auto [u,b]:pred[vertex]){
        st.push_back(vertex);
        letters.push_back(b);
        trace(u,boundary);
        letters.pop_back();
        st.pop_back();
    }
}

int main(int argc,char**argv){
    if(argc!=2)return 2;
    int cap=stoi(argv[1]);
    assert(cap>=64 && cap<=120);
    setup();
    assert(A[root][1]==sat && A[sat][1]==sat);
    for(int u=0;u<N;u++)for(int digit=0;digit<3;digit++){
        int v=A[u][digit+1];
        int q=digit?min(A[A[v][2]][0],A[A[v][3]][0]):2*min(A[u][0],A[v][0]);
        if(q>cap)continue;
        assert(q>0 && q%2==0);
        for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++){
            int x=A[v][a+1], y=A[x][b+1], z=A[y][c+1];
            if(A[z][0]<=243){
                ++exact;
                assert(2*A[z][0]<=9*q-6);
                continue;
            }
            ++overflow;
            letters={c,b,a,digit};
            st={z,y,x,v};
            trace(u,9*q/2);
        }
    }
    // Empty prefix has no incoming edge.
    for(int i=1;i<=3;i++)for(int j=1;j<=3;j++)for(int k=1;k<=3;k++)
        assert(A[A[A[A[root][i]][j]][k]][0]<=6);
    cerr<<"exact "<<exact<<" overflow "<<overflow<<" visits "<<visits<<" products "
        <<products<<" minimum product gap "<<productGap<<" depth "<<maxDepth
        <<" pending "<<pending<<" unique "<<suffixes.size()<<endl;
    assert(productGap>=3);
    for(auto& [s,boundary]:suffixes)cout<<s<<" "<<boundary<<"\n";
}
