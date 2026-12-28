from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

base = Path('../scale13').resolve()
src = (base/'reduce.cpp').read_text()
src = src[:src.index('    void run(')] + Path('next.inc').read_text() + src[src.index('int main'):]
src = src.replace('32076+i','i')
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'main.cpp'
    cpp.write_text(src)
    run(['c++','-I',str(base),'-O3','-std=c++17','-pthread',str(cpp),'-o',tmp+'/scan'],check=True)
    data=run([tmp+"/scan",sys.argv[1],"403"],check=True,text=True,stdout=-1).stdout
    for line in data.splitlines():
        fields=line.split()
        if fields[0]=='live':
            prefix=''.join(str(int(x)+1) for x in f'{int(fields[1]):013b}')
            print("last",prefix+''.join(fields[2:5]),"p",fields[5],"orientation",fields[6],"h",fields[7])
        elif fields[0]=='count':
            print(line)
        else:
            print("gap",9*(int(fields[0])-187),fields[1])
