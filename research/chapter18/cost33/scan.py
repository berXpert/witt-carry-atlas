"""Joint midpoint tests from degree-814 representatives."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

base=Path('../scale13').resolve()
src=(base/'reduce.cpp').read_text()
assert all(term in src for term in ('integral(C,cost,594,e','integral(C,cost,702,-1','D,4),810,e'))
unit=(base/'unit.cpp').read_text().replace('N=1943','N=3645')
src=src.replace('#include "unit.cpp"',unit)
src=src.replace('struct Reduced:Search {', '''
#include <vector>
#include <pthread.h>
#include <tuple>
#include <map>
using Counts=std::map<std::tuple<int,int,int>,int>;
std::vector<std::tuple<std::string,int,int,int>> jobs[2048];
struct Reduced:Search {
    Counts counts;''')
src=src[:src.index('    void next(')]+Path('../cost30/plus.inc').read_text().split('    void test')[0]+Path('middle.inc').read_text()+src[src.index('int main'):]
src=src.replace('assert(argc==3);','''assert(argc==3);
    int prefix,p,s,q;
    std::string tail;
    while(std::cin>>prefix>>tail>>p>>s>>q)jobs[prefix].push_back({tail,p,s,q});''')
src=src.replace('std::thread a(worker),b(worker);', """
    pthread_attr_t attr;
    assert(!pthread_attr_init(&attr));
    assert(!pthread_attr_setstacksize(&attr,8388608));
    pthread_t a,b;
    auto invoke=[](void* arg)->void* {(*static_cast<decltype(worker)*>(arg))();return nullptr;};
    assert(!pthread_create(&a,&attr,invoke,&worker));
    assert(!pthread_create(&b,&attr,invoke,&worker));
""").replace('a.join();b.join();','assert(!pthread_join(a,nullptr));assert(!pthread_join(b,nullptr));')
src=src.replace('vector<Hist>','vector<Counts>').replace('results[z]=r.hist','results[z]=r.counts')
src=src.replace('r.run(rec,k);','for(int j=0;j<4;j++)if(!jobs[4*k+j].empty()){r.run(rec,k);break;}')
src=src[:src.index('    Hist total{}')]+r'''
    Counts total;
    for(auto &rec:results)for(auto &p:rec)total[p.first]+=p.second;
    for(auto &hist:{results[0],total}){
        int sum=0;
        for(auto &p:hist){
            auto [d,c,k]=p.first;
            std::cout<<d<<" "<<c<<" "<<k<<" "<<p.second<<"\n";
            sum+=p.second;
        }
        std::cout<<"count "<<sum<<"\n";
    }
}
'''
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'main.cpp'
    cpp.write_text(src)
    jobs=[]
    for line in Path(sys.argv[2]).read_text().splitlines():
        w,s,d,cut,x,y,c,tags=line.split()
        assert len(x)==len(y)==20 and len(c)==17 and len(d)==1
        assert int(cut)<=3**16 and len(w) in (37,39)
        prefix=int(w[:11].translate(str.maketrans('12','01')),2)
        tail=w[11:15]+x+y+d+str(int("0x" in tags))+"".join(str(int(s)*int(a)%3) for a in c)+str(int(len(w)==37))
        jobs.append(f'{prefix} {tail} {cut} {s} {d}')
    print('sparse',len(jobs),flush=True)
    data='\n'.join(sorted(jobs))+'\n'
    run(['c++','-I',str(base),'-O3','-std=c++17',str(cpp),'-o',tmp+'/scan'],check=True)
    run([tmp+'/scan',sys.argv[1],sys.argv[3]],text=True,input=data,check=True)
