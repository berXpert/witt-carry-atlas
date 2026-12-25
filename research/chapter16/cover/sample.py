from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
from forecast import neg
from pathlib import Path
groups={}
for line in Path(sys.argv[2]).read_text().splitlines():
    v=line.split()[0]
    for w in [v,neg(v)]:groups.setdefault(w[:7],set()).add(w)
def run(ws):
    return subprocess.check_output([sys.argv[1]],input='\n'.join(sorted(ws))+'\n',text=True)
with ThreadPoolExecutor(max_workers=7) as pool:
    for s in pool.map(run,sorted(groups.values(),key=lambda ws:-len(ws))):print(s,end='',flush=True)
