from pathlib import Path
from tempfile import NamedTemporaryFile
import sys
with NamedTemporaryFile(mode='w') as jobs:
    for line in Path('descend.txt').read_text().splitlines()[1:-2]:
        w,s,g=line.split()
        print(int(w[:11].translate(str.maketrans('12','01')),2),w[11:],s,g,0,file=jobs)
    jobs.flush()
    sys.argv.insert(2,jobs.name)
    exec(Path('scan.py').read_text().replace("Path('plus.inc').read_text()","Path('plus.inc').read_text().split('    void test')[0]+Path('middle.inc').read_text()").replace("'9*i'","'i'"))
