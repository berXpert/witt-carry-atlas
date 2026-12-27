from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

base = Path('../scale13').resolve()
src = (base/'reduce.cpp').read_text()
src = src[:src.index('    void next(')] + Path('next.inc').read_text() + src[src.index('int main'):]
src = src.replace('32076+i','i')
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'main.cpp'
    cpp.write_text(src)
    run(['c++','-I',str(base),'-O3','-std=c++17','-pthread',str(cpp),'-o',tmp+'/scan'],check=True)
    data=run([tmp+'/scan',sys.argv[1],'403'],check=True,text=True,stdout=-1).stdout
    for line in data.splitlines():
        if line.startswith('delay'):
            _,code,digit,sign,u=line.split()
            stem=''.join(str(int(c)+1) for c in f'{int(code):013b}')
            print('unprefixed delay',stem+digit+sign+str(3-int(sign)),u)
        elif line.startswith('count'):
            print(line)
        else:
            r,n=map(int,line.split())
            if r<500:
                print("delay",r+2458,n)
            elif r<1000:
                print("plus",r+1400,n)
            else:
                print("minus",r,n)
