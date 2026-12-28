from jobs import write
from pathlib import Path
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
src=Path("graph.inc").read_text()+Path('../scale13/reduce.cpp').read_text().split('    void next(')[0]+Path('test.inc').read_text()
with TemporaryDirectory() as tmp:
    cpp=Path(tmp)/'check.cpp'
    cpp.write_text(src)
    sp.run(['c++','-std=c++17','-O3','-I../scale13',str(cpp),'-o',tmp+'/scan'],check=True)
    with open(tmp+'/jobs','w') as f:
        write(f)
    with open(tmp+'/jobs') as f:
        lines=sp.check_output([tmp+'/scan',*sys.argv[1:]],stdin=f,text=True).splitlines()
    assert len(lines)==806
    baseline=sorted(w for line in Path('../contact25/tails.txt').read_text().splitlines()
                    if line.startswith('winners ') for w in line.split()[2:])
    groups={}
    print("z early middle late offsets exceptional N6 N7 N8 set")
    for z in range(403):
        stats=lines[2*z]
        winners=tuple(sorted(lines[2*z+1].split()))
        if not z:
            assert list(winners)==baseline
        assert list(map(int,stats.split()))==[z,448,0,64,488,164]+([8,12,8] if z else [12,14,12])
        assert len(set(winners))==len(winners)
        group=groups.setdefault(winners,len(groups))
        assert group==int(z>0)
        print(stats,group)
    for winners,group in groups.items():
        for w in winners:
            print("set",group,(len(w)-9)//2,w)
