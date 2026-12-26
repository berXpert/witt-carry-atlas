"""Check the signed degree of the difference by direct integral ghost rows."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
D=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D/'truncate'))
from check import build
with TemporaryDirectory() as tmp:
    build(D/'ancestry/scan.cpp',Path(tmp))
    rows={n:subprocess.check_output([tmp+'/gen',str(n)]).splitlines() for n in range(1,10)}
    for n in range(1,6):
        count=0
        for i,line in enumerate((Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()):
            m,e,p,q=map(int,line.split())
            if not i%3 or e!=2*m:continue
            b=1 if p>q else 2
            x=rows[n+3][27*i+4*(3-b)]
            y=rows[n+4][81*i+12*b]
            assert x[:7*m]==y[:7*m]
            assert (y[7*m]-x[7*m])%3==rows[n][i][m]-48!=0
            count+=1
        print(n,count)
