// 815 slots, modulus 2187. Each convolution entry is <=815*2186*2.
#include "../decoder/transition.cpp"
#include <array>
#include <cassert>
#include <thread>
#include <fstream>
#include <string>
#include <atomic>
#include <iostream>
using Slot=unsigned short;
using Vec=std::vector<Slot>;
constexpr int N=815;

struct Search {
    int s,count;
    const Slot* delta;
    std::array<char,4+4+221+653+491> buf;
    void visit(const Slot* a,int level,std::ofstream& file) {
        const int width=N*count;
        Vec kids(3*width);
        compute(s,N,count,delta,a,kids.data());
        int low=level==6?36:level==7?54:level==8?108:162;
        if(level>=6) {
            int top=level<=7?low+3:level==8?328:814;
            int offset=level==6?0:level==7?4:level==8?8:229;
            for(int k=0;k<=top;++k){
                assert(a[k]%s==0);
                if(k<low) assert(!a[k]);
                else buf[offset+k-low]=a[k]/s;
            }
        }
        if(level<9) {
            for(int b=1;b<=2;++b) visit(kids.data()+b*width,level+1,file);
        } else {
            for(int k=0;k<N;++k) {
                assert(kids[k]%s==0 && a[k]%s==0);
                if(k<324) assert(kids[k]==a[k]);
                else buf[882+k-324]=(3+kids[k]/s-a[k]/s)%3;
            }
            file.write(buf.data(),buf.size());
        }
    }
};
extern "C" int gather(int s,int count,const Slot* delta,const Slot* root,const char* folder) {
    assert(s==729);
    int width=N*count;
    std::vector<Vec> rows{Vec(root,root+width)};
    Vec kids(3*width);
    while(true){
        compute(s,N,count,delta,rows.back().data(),kids.data());
        if(std::equal(rows.back().begin(),rows.back().end(),kids.begin()))break;
        rows.emplace_back(kids.begin(),kids.begin()+width);
        assert(rows.size()<500);
    }
    std::cerr<<"starts "<<rows.size()<<"\n";
    std::atomic<int> next{0};
    auto work=[&](){
        Search visit{s,count,delta,{}};
        for(;;) {
            int i=next.fetch_add(1);
            if(i>=int(rows.size()))break;
            std::ofstream file(std::string(folder)+"/"+std::to_string(i),std::ios::binary);
            visit.visit(rows[i].data(),0,file);
            assert(file.good());
            if(!(i%50))std::cerr<<"batch "<<i<<"\n";
        }
    };
    std::thread a(work),b(work);
    work();a.join();b.join();
    return rows.size();
}
