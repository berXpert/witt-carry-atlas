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
    data=run([tmp+"/scan",sys.argv[1],"403"],check=True,text=True,stdout=-1).stdout
    for line in data.splitlines():
        key,value=line.split()
        labels={"1500":"gap-over-1458","1550":"gap-1458-silent","1600":"gap-1458-tie"}
        print(labels.get(key,key),value)
