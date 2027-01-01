// Pruned version of the two-place ghost replay for ss0s0ss0s0ssssssss.
// Compile with -DFORMAL_INPUT to use the generated formal.cpp instead.
#define main chapter_replay_main
#ifdef FORMAL_INPUT
#include "formal.cpp"
#else
#include "../replay/long.cpp"
#endif
#undef main

namespace {
const string mask = "ss0s0ss0s0ssssssss";
#ifdef FORMAL_INPUT
const string opening = "";
constexpr int places = 1;
#else
const string opening = "2201000";
constexpr int places = 2;
#endif
constexpr int offset = 4096;
struct Prefix {
    string word;
    int index = 0;
    int id = 0;
    int ord = 0;
    bool need = true;
    array<int,3> child = {};
};
vector<Prefix> nodes;

int add(const string &word, int bits) {
    int id = (int)nodes.size();
    nodes.push_back(Prefix{word,bits,id});
    if (word.size()+2 < mask.size()) {
        bool zero = mask[word.size()] == '0';
        for(int d = zero?0:1; d <= (zero?0:2); ++d) {
            int child = add(word + to_string(d), zero ? bits : 2*bits + d-1);
            nodes[id].child[d] = child;
        }
    }
    return id;
}

void visit(const H &h,int i,Prefix &node) {
    if (!node.need) return;
    if (i==N-2) {
        int id=offset+node.index;
        go(h,i,id);
        node.ord=tree[id].ord;
        node.need=tree[id].need;
        return;
    }
    if (!node.ord) {
        for(int t=0;t<K;t++) {
            assert(h[i][t]%Q[i]==0);
            if(h[i][t]%Q[i+1]) {node.ord=t+1;break;}
        }
    }
    node.need=!node.ord;
    for(int d=0;d<3;d++) if (node.child[d]) {
        auto &c=nodes[node.child[d]];
        if (c.need) visit(step(h,i,d),i+1,c);
        node.need|=c.need;
    }
}

void run(int place,vector<int> &out,vector<string> &labels) {
    nodes.clear();
    add("",0);
    tree.clear();
    tree.resize(20*offset);
    for(int id=offset;id<2*offset;++id) {
        // Only the four sign/sign grandchildren are requested.
        tree[3*id+1].need=false;
        for(int a=1;a<=2;a++)tree[3*(3*id+1+a)+1].need=false;
    }
    for(int k=128;nodes.front().need;k*=2) {
        assert(k<=262144);
        K=k;
        H h=start(place);
        int i=1;
        for(char c:opening) { h=step(h,i,c-'0'); ++i; }
        visit(h,i,nodes.front());
        if(k>=4096) {
            int remaining=0;
            for(auto &v:nodes) if(v.need && v.word.size()==16) ++remaining;
            fprintf(stderr,"place %d, precision %d, remaining parents %d\n",place,k,remaining);
        }
    }
    int factor=1+place;
    auto emit=[&](const string &s,int a) {
        assert(a>1);
        if(!place)labels.push_back(s);
        else assert(s==labels.at(out.size()));
        out.push_back((a-1)*factor);
    };
    for(const auto &node:nodes) {
        emit(node.word,node.ord);
        if(node.word.size()!=16)continue;
        for(int d=1;d<=2;++d) {
            int id=3*(offset+node.index)+1+d;
            string q=node.word+to_string(d);
            emit(q,tree[id].ord);
            for(int e=1;e<=2;++e)emit(q+to_string(e),tree[3*id+1+e].ord);
        }
    }
}
}

int main() {
    assert(sizeof(I)==8);
    Q[0]=1;
    for(int j=1;j<30;j++)Q[j]=3*Q[j-1];
    N=int(opening.size()+mask.size())+1;
    assert(N<=26);
    M=Q[N+1];
    vector<string> labels;
    vector<int> output[places];
    for(int i=0;i<places;++i)run(i,output[i],labels);
    assert(count_if(labels.begin(),labels.end(),[](const string &w){return w.size()==18;})==16384);
    for(int i=0;i<(int)labels.size();++i) {
        printf("%s",labels[i].empty()?"-":labels[i].c_str());
        for(auto &row:output)printf(" %d",row.at(i));
        puts("");
    }
}
