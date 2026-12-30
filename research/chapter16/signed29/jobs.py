"""Regenerate the selected words in deterministic order with batched scan processes."""
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
from pathlib import Path
import subprocess
import sys


def prefixes(n):
    if n == 13:
        return list(range(36))+list(range(81, 99))+list(range(243, 270))+list(range(513, 540))
    assert n == 14
    return list(range(13))


def ranges(n, xs):
    if n == 14:
        for x in xs:
            yield 2187*x, 2187*x+243
    else:
        for _, pairs in groupby(enumerate(xs), lambda pair: pair[1]-pair[0]):
            piece = [x for _, x in pairs]
            yield 729*piece[0], 729*(piece[-1]+1)


def run(i):
    xs = prefixes(n)
    cut = xs[i*len(xs)//count:(i+1)*len(xs)//count]
    name = f'part{n}.{i}'
    args = [scanner, str(n), '3' if n == 13 else '2']
    args += [str(t) for interval in ranges(n, cut) for t in interval]
    with (folder/name).open('wb') as data, (folder/(name+'.log')).open('wb') as log:
        subprocess.run(args, stdout=data, stderr=log, check=True)
    fields = (folder/(name+'.log')).read_text().split()
    assert fields[-2] == 'checks'
    assert sum(map(int, fields[-18:-2:2])) == int(fields[-1])
    print(name, 'products', fields[-1], 'max residual', max(map(float, fields[-17:-2:2])),
          flush=True)
    return name


if __name__ == '__main__':
    if len(sys.argv) != 4 or not __debug__:
        raise SystemExit('Usage: python3 -B jobs.py SCANNER DIRECTORY JOBS')
    scanner, folder = (Path(t).resolve() for t in sys.argv[1:3])
    with ThreadPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for n in (13, 14):
            count = min(len(prefixes(n)), int(sys.argv[3]))
            (folder/f'table{n}').write_bytes(b''.join(
                (folder/part).read_bytes() for part in pool.map(run, range(count))))
