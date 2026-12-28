from pathlib import Path
from tempfile import NamedTemporaryFile
import sys
with NamedTemporaryFile(mode='w') as jobs:
    lines=Path(sys.argv.pop(2)).read_text().splitlines()
    for line in lines:
        w,s,d,cut,x,y,c,tags=line.split()
        assert len(x)==len(y)==20
        print(int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]+x+y+d+str(int("0x" in tags))+"".join(str(int(s)*int(a)%3) for a in c)+str(int(len(w)==31)),cut,s,d,file=jobs)
    jobs.flush()
    sys.argv.insert(2,jobs.name)
    exec(Path('scan.py').read_text().replace('177148','120000').replace("Path('plus.inc').read_text()","Path('plus.inc').read_text().split('    void test')[0]+Path('middle.inc').read_text()").replace("'9*i'","'i'"))
