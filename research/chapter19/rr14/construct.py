"""RR14. Transfer two grid lines to any two of the three ternary positions."""
from collections import defaultdict
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

here = Path(__file__).resolve().parent
old = (here.parent/'rr13/rows.txt').read_text().splitlines()


def transfer(line, omitted):
    row = defaultdict(int)
    for term in line.split():
        key,weight = term.split(':')
        p = list(map(int,key))
        x = p[0]
        if p[1] and (p[5]-p[22])%3==x and p[23]==x*omitted%3:
            # Holding u fixed, move V9 by t and U9,V27 by -t.
            # A missing affine value is minus the sum of the other two.
            for t in (1,2):
                q = p.copy()
                for i in (8,23,29):
                    q[i] = (q[i]+(t if i==23 else -t))%3
                row[''.join(map(str,q))] -= int(weight)
        else:
            row[key] += int(weight)
    return ' '.join(f'{p}:{w%3}' for p,w in sorted(row.items()) if w%3)


if __name__=='__main__':
    for omitted in range(3):
        for line in old:
            print(transfer(line,omitted))
