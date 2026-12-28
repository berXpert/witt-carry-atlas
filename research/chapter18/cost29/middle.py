from pathlib import Path
from tempfile import NamedTemporaryFile
import sys
with NamedTemporaryFile(mode='w') as jobs:
    for line in Path(sys.argv.pop(2)).read_text().splitlines():
        w,s,d,cut,x,y,c,f,tags=line.split()
        assert len(x)==len(y)==20
        print(int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]+x+y+d+str(int(s)*int(c)%3)+str(int('0x' in tags))+str(int(s)*int(f)%3),cut,s,d,file=jobs)
    jobs.flush()
    sys.argv.insert(2,jobs.name)
    exec(Path('scan.py').read_text().replace('59050','120000').replace("Path('plus.inc').read_text()","Path('plus.inc').read_text().split('    void test')[0]+Path('middle.inc').read_text()").replace("'9*i'","'i'"))
