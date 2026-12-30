"""Generate tables in T using at most JOBS simultaneous single-process scans."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

from extract import extra_prefixes


def run(job):
    name, n, *ranges = job
    with (folder/name).open('wb') as out, (folder/(name+'.log')).open('wb') as log:
        subprocess.run([scanner, str(n), *map(str, ranges)], stdout=out, stderr=log, check=True)
    fields = (folder/(name+'.log')).read_text().split()
    assert fields[-2] == 'checks'
    assert sum(map(int, fields[-18:-2:2])) == int(fields[-1])
    print(name, 'products', fields[-1], 'max residual', max(map(float, fields[-17:-2:2])),
          flush=True)
    return name


def combine(name, parts):
    (folder/name).write_bytes(b''.join((folder/part).read_bytes() for part in parts))


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit('Usage: python3 -B jobs.py SCANNER T JOBS')
    scanner, folder = (Path(t).resolve() for t in sys.argv[1:3])
    with ThreadPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        list(pool.map(run, [('table'+str(n), n, 0, 3**(n-1)) for n in range(5, 11)]))
        for n, step in ((11, 6561), (12, 8748)):
            parts = [(f'{n}.{i}', n, i*step, (i+1)*step) for i in range(9)]
            combine('table'+str(n), pool.map(run, parts))
        parts = [(f'extra.{i}', 12,
                  *(u for x in extra_prefixes(i) for u in (729*x, 729*x+243)))
                 for i in range(9)]
        combine('extra12', pool.map(run, parts))
        parts = [(f'side.{i}', 12,
                  *(u for x in extra_prefixes(i) for u in (729*x+243, 729*x+252)))
                 for i in range(9)]
        combine('side12', pool.map(run, parts))
