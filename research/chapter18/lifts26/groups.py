from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'lifts25'))
from words import generate
from stabilizer import last,starts,step,envelope


def groups(words):
    rows=defaultdict(list)
    for (sig,e,y),word in words.items():
        rows[sig,e,y[81]].append((y,word))
    for (sig,e,z),jets in sorted(rows.items()):
        if len(jets)==1:continue
        data=sorted((last(e,y,True),y,w) for y,w in jets)
        if data[0][0]!=data[-1][0]:
            yield sig,e,data
