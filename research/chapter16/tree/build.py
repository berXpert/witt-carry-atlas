"""Render a standalone explorer from the census and the paired path tests."""
from array import array
from base64 import b64encode
from pathlib import Path
from branches import forecasts,neg
from score import load
import gzip,json,sys
here=Path(__file__).resolve().parent
folder=Path(sys.argv[1])
data=array('H')
for n in range(1,14):
    with open(folder/f'atlas{n}') as f:
        start=len(data)
        data.extend(int(v) for l in f for v in l.split())
        assert len(data)-start==4*3**n
if sys.byteorder!='little':data.byteswap()
packed=b64encode(gzip.compress(data.tobytes(),compresslevel=5,mtime=0)).decode()
bad=[l.split()[0] for l in (here.parent/'predict/results.txt').read_text().splitlines() if not l.startswith('summary')]
t=load(sys.argv[2])
pred={}
for w,k,x,y,X,Y in forecasts():
    for z in [w,neg(w)]:pred[z]=[k,x,y,X,Y] if z==w else [k,X,Y,x,y]
assert set(pred)==set(t)
s=(here/'template.html').read_text()
for key,v in [('PACKED',packed),('BAD',bad),('OBSERVED',t),('FORECAST',pred)]:
    s=s.replace('@'+key+'@',json.dumps(v,separators=(',',':')))
Path(sys.argv[3]).write_text(s)
