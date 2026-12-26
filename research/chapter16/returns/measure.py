"""Run from any directory. Requires g++ with OpenMP and GMP."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import sys
if "--extra" in sys.argv:
    from extra import forecast
else:
    from forecast import forecast
import os

here=Path(__file__).parent
source=(here.parent/'states/direct.cpp').read_text()
for old,new in [
    ('592000','60000'),('w.size()>=14','w.size()==15 || w.size()==17'),
    ('w.size()==23','w.size()==17'),('i<=23','i<=17'),('i<=25','i<=19')
]:
    assert old in source
    source=source.replace(old,new)
with TemporaryDirectory() as tmp:
    f=Path(tmp)/'panel.cpp'
    f.write_text(source)
    exe=f.with_suffix('')
    run(['g++','-std=c++17','-O3','-fopenmp',str(f),'-lgmpxx','-lgmp','-o',str(exe)],check=True)
    words=[x for w,_,_ in forecast() for x in (w,w.translate(str.maketrans('12','21')))]
    env=os.environ.copy()
    env.setdefault('OMP_NUM_THREADS','6')
    measured=run([str(exe)],input='\n'.join(words)+'\n',text=True,env=env,
                 check=True,stdout=-1).stdout
    for row in sorted(measured.splitlines()):
        print(row)
