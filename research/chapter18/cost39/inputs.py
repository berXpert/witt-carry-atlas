"""Emit the two coupled jets for just the twenty relevant 15-unit prefixes."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

base=Path('../scale13').resolve()
src=(base/'reduce.cpp').read_text().replace('#include "unit.cpp"',(base/'unit.cpp').read_text().replace('N=1943','N=3975'))
helper=Path('../cost30/plus.inc').read_text().split('    void test')[0]
helper=helper.replace('1457','1458').replace('2915','2916').replace('728','1058').replace('3644','3974')
src=src[:src.index('    void next(')]+'''
    int id;
    std::string suffix;
    void next(const Row& A,const Row& B,int prefix){
        if(prefix!=id)return;
        Row A2=mul(A,A,652),A3=cube(A),A4=mul(A3,A,652),A5=mul(A3,A2,166);
        Row savedX,savedY;
        auto tail=suffix;
        int p=0;
'''+helper[helper.index('            int i=tail'):].replace('        }\n    }\n    void finish','    }\n    void finish')+r'''
    void test(const Row& X,const Row& Y,std::string,int,int,std::string){
        for(int i=0;i<=595;i++)std::cout<<X[2187+i];
        std::cout<<" ";
        for(int i=0;i<=1787;i++)std::cout<<Y[2187+i];
        std::cout<<"\n";
    }
};
int main(int argc,char**argv){
    Reduced r{};
    int z;
    while(std::cin>>z>>r.id>>r.suffix){
        std::ifstream f(std::string(argv[1])+"/"+std::to_string(z),std::ios::binary);
        Record a{};
        f.seekg((r.id/4)*a.size());
        f.read(reinterpret_cast<char*>(a.data()),a.size());assert(f);
        std::cout<<z<<" "<<r.id<<" "<<r.suffix<<" ";
        r.run(a,r.id/4);
    }
}
'''
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'inputs.cpp'
    cpp.write_text(src)
    run(['c++','-I',str(base),'-O3','-std=c++17',str(cpp),'-o',tmp+'/inputs'],check=True)
    jobs=[]
    for z in range(403):
        records='positive' if z else 'silent'
        keys={(a,b[:4]) for a,b,k in (line.split() for line in Path('../cost38/'+records+'.txt').read_text().splitlines())}
        for a,b in sorted(keys):jobs.append(f'{z} {a} {b}\n')
    run([tmp+'/inputs',sys.argv[1]],input=''.join(jobs),text=True,check=True)
