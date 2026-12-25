import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'cover'))
from forecast import neg,alerts
def roots(n):return sorted(w[:-5] for w in alerts(False,n) if w.endswith('022011122'))
if __name__=='__main__':
 for n in map(int,sys.argv[1:]):
  for w in roots(n):print(w,neg(w))
