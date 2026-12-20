from collections import Counter
import re
from contextlib import ExitStack
with ExitStack() as cm:
 out=[cm.enter_context(open(f'set{i}','w')) for i in range(5)]
 counts=Counter()
 for row in open('words'):
    w=row.strip();a=''.join(str(len(r)) for r in re.findall('[12]+',w));counts[a]+=1
    k=len(w)-len(w[1:].lstrip("0"))-1
    idx=(int(w[0])-1)*2+(k>15) if k else 4
    out[idx].write(row)
print(counts)
