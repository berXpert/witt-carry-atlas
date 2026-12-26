"""Check the internal consistency of saved or replayed tables without regeneration."""
import sys, csv, gzip, json
from collections import Counter
from math import prod
from pathlib import Path


def verify(folder):
    for f in sorted(folder.glob('audit-*.json')):
        data = json.loads(f.read_text())
        n = data['n']
        seen = set()
        stats = Counter()
        candidates = {int(d): i for i,d in enumerate(map(int,data['balanced_depth']))}
        canon = tuple(data['canonical'])
        canon_ok = False
        with gzip.open(folder/f'sets-{n}.csv.gz','rt') as g:
            rows = csv.reader(g)
            next(rows)
            for row in rows:
                t = tuple(map(int,row))
                s, r = t[:n], t[n:]
                assert len(r)==n and s == tuple(sorted(set(s)))
                key = sum(1<<candidates[d] for d in s)
                assert key not in seen
                seen.add(key)
                stats[r] += 1
                if s == canon:
                    canon_ok = list(r)==data['canonical_ranks']
        assert canon_ok and len(seen)==data['valid']==prod(data['block_sizes'])
        assert stats == Counter({tuple(e['ranks']):e['count'] for e in data['profiles']})
        for j, buckets in enumerate(data['cuts']):
            counts=Counter()
            direct=Counter()
            for v in buckets:
                counts[n-v['high_count']+v['high_rank']-v['overlap']]+=v['count']
            for r,c in stats.items():
                direct[r[j]] += c
            assert counts == direct
        print(n,len(seen),'distinct sets checked')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    verify(Path(sys.argv[1] if len(sys.argv)>1 else 'results'))
