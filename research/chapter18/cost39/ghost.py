"""Direct, unprefixed row-15 ghost controls at the new cut."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
src=Path('../ghost33/ghost.cpp').read_text().replace('12393','12723')
prefixes=sorted({line[:15] for line in Path('../cost38/residual.txt').read_text().splitlines()})
src=src[:src.index('    for (char c:std::string("2111"))')]+r'''
    std::string w;
    while (std::cin>>w){
        Table t=root;
        for(char c:w)t=step(t,c-'0');
        auto A=lift(t[0]),B=lift(step(t,0)[0]);
        int key=0;
        for(int i=0;i<11;i++)key=2*key+w[i]-'1';
        std::cout<<0<<" "<<key<<" "<<w.substr(11)<<" ";
        for(int i=0;i<=595;i++)std::cout<<A[6561+i];
        std::cout<<" ";
        for(int i=0;i<=1787;i++)std::cout<<(B[10935+i]+3-A[10935+i])%3;
        std::cout<<"\n";
    }
}
'''
from subprocess import check_output
with TemporaryDirectory() as temp:
    cpp=Path(temp)/'ghost.cpp'
    cpp.write_text(src)
    flags=check_output(['pkg-config','--cflags','--libs','gmp'],text=True).split()
    run(['c++','-O3','-std=c++17',str(cpp),'-lgmpxx',*flags,'-o',temp+'/ghost'],check=True)
    run([temp+'/ghost'],input='\n'.join(prefixes)+'\n',text=True,check=True)
