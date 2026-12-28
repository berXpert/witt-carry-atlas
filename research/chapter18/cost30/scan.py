from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

base=Path('../scale13').resolve()
src=(base/'reduce.cpp').read_text()
unit=(base/'unit.cpp').read_text().replace('N=1943','N=3645').replace('array<int,N+1>','array<int,177148>')
src=src.replace('#include "unit.cpp"',unit)
src=src.replace('struct Reduced', '''
#include <vector>
#include <pthread.h>
#include <tuple>
std::vector<std::tuple<std::string,int,int,int>> jobs[2048];
struct Reduced''')
src=src[:src.index('    void next(')]+Path('plus.inc').read_text()+src[src.index('int main'):]
src=src.replace('i<=N;++i','i<177148;++i').replace('32076+i','9*i').replace('assert(argc==3);','''assert(argc==3);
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
src=src.replace('r.run(rec,k);','for(int j=0;j<4;j++)if(!jobs[4*k+j].empty()){r.run(rec,k);break;}')
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'main.cpp'
    cpp.write_text(src)
    jobs=Path(sys.argv[2]).read_text().splitlines()
    print('sparse',len(jobs),flush=True)
    data=Path(sys.argv[2]).read_text()
    run(['c++','-I',str(base),'-O3','-std=c++17',str(cpp),'-o',tmp+'/scan'],check=True)
    run([tmp+'/scan',sys.argv[1],sys.argv[3]],text=True,input=data,check=True)
