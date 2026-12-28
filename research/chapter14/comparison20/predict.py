"""Summarize the committed ranks and predictions without reading any hit data."""
import csv
from pathlib import Path
from collections import defaultdict

def read_rows():
    with Path(__file__).with_name("forecast.csv").open() as f:
        for row in csv.reader(f):
            yield (*map(int, row[:-1]), float(row[-1]))

def predict():
    rows = list(read_rows())
    for n in (13,103):
        pairs = defaultdict(set)
        for den,b,c,r,s,rank,*_ in rows:
            if den == n:
                pairs[b,c].add(rank)
        for subset in ("all", "mixed ranks", "16 roots", "64 roots"):
            group = [v for v in rows if v[0] == n and
                     (subset=="all" or subset=="mixed ranks" and len(pairs[v[1],v[2]])==2
                      or subset==f"{v[6]} roots")]
            total = sum(v[-1] for v in group)
            full = sum(v[-1] for v in group if v[5]==4)
            print(n,subset,len(set(v[1:3] for v in group)),len(group),
                  sum(v[5]==4 for v in group),sum(v[-2] for v in group),
                  min(v[-2] for v in group),max(v[-2] for v in group),
                  total,full,full/total)

if __name__=="__main__":
    predict()
