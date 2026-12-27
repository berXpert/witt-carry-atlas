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
    data=run([tmp+'/scan',sys.argv[1],"403"],check=True,text=True,stdout=-1).stdout
    labels={13:"minus-late",17:"plus-gap-above-486",261:"plus-gap-486"}
    for line in data.splitlines():
        key,value=line.split()
        print(key if key=="count" else labels.get(int(key),"minus-offset "+key),value)
