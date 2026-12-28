"""Independent forward recurrence on a deterministic sample from every shard."""
from pathlib import Path
from subprocess import check_output
from sys import argv
from collections import Counter
base=Path(argv[1])
code=Path('../cost33/forms.py').read_text().replace('4782969','43046721').replace('387420489','3486784401').replace('range(1,17)','range(1,19)').replace('terms=[0]*17','terms=[0]*19')
ns={'__name__':'forward'}
exec(code,ns)
for plus in (False,True):
    group=Counter()
    sample=[]
    for i in range(8):
        path=base/f'jobs{i}' if plus else base/'21'/f'part{i}'
        with path.open() as stream:
            for line in stream:
                key=(i,*line.split()[-3:])
                if group[key]<2:sample.append(line)
                group[key]+=1
    out=check_output([str(base/'form')]+(['plus'] if plus else []),text=True,input=''.join(sample))
    it=iter(out.splitlines())
    for line in sample:
        if plus:
            prefix,t,p,_,_=line.split()
            w=''.join(str(int(c)+1) for c in f'{int(prefix):011b}')+t
            s,g,d,p=1,0,0,int(p)
        else:
            w,s,g,d=line.split()
            s,g,d,p=int(s),int(g),int(d),0
        for sign in range(1,2 if plus else 3):
            raw=w if sign==1 else w.translate(str.maketrans('12','21'))
            a=sign*s%3
            depth,k,x,y,c,tags=ns['make'](raw,a,g,d,p)
            tail=raw[11:15]+x+y+str(depth)+str(int('0x' in tags.split(',')))+''.join(str(a*int(v)%3) for v in c)+str(int(plus))
            key=int(raw[:11].translate(str.maketrans('12','01')),2)
            assert next(it)==f'{key} {tail} {k} 0 0'
    assert not list(it)
    print('plus' if plus else 'minus',len(group),len(sample),len(out.splitlines()))
