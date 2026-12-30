"""Generate or resume the missing 162-triple blocks, using at most JOBS workers."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import time


def cached():
    return sorted({*range(36), *range(81,99), *range(243,270), *range(513,540),
                   *range(0,729,27)})


def missing():
    return sorted(set(range(729))-set(cached()), key=lambda x:(x%3,x))


def check(data, log, xs):
    fields = log.read_text().split()
    spans = [str(729*x+offset) for x in sorted(xs) for offset in (0,486)]
    assert fields[:-18] == ['13']+spans and fields[-2] == 'checks'
    total = sum(map(int,fields[-18:-2:2]))
    assert total == int(fields[-1])
    error = max(map(float,fields[-17:-2:2]))
    rows = data.read_bytes().splitlines()
    assert len(rows) == 162*len(xs)
    assert all(len(r)==15 and not set(r)-set(b'012') for r in rows)
    return total, error


def run(xs):
    data = folder/f'words{xs[0]}'
    log = data.with_suffix('.log')
    if not data.exists():
        args = [str(scanner),'13','3']
        args += [str(729*x+offset) for x in sorted(xs) for offset in (0,486)]
        start = time.time()
        tmp = data.with_suffix('.tmp')
        with tmp.open('wb') as out, log.open('wb') as err:
            subprocess.run(args,stdout=out,stderr=err,check=True)
        # The last prefix ending in zero can share a block with the
        # first one ending in one. Scan intervals in increasing order,
        # then put the results back in the requested prefix order.
        if xs!=sorted(xs):
            rows=tmp.read_bytes().splitlines(keepends=True)
            assert len(rows)==162*len(xs)
            pieces=dict(zip(sorted(xs), [rows[i:i+162] for i in range(0,len(rows),162)]))
            tmp.write_bytes(b''.join(b''.join(pieces[x]) for x in xs))
        total,error = check(tmp,log,xs)
        tmp.replace(data)
        print(time.ctime(),xs,'seconds',round(time.time()-start),
              'products',total,'error',error,flush=True)
    return check(data,log,xs)


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit('Use python3 -B blocks.py SCANNER DIRECTORY JOBS')
    scanner,folder = [Path(arg).resolve() for arg in sys.argv[1:3]]
    xs = missing()
    assert len(xs)==599
    with ThreadPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        info = list(pool.map(run,[xs[i:i+2] for i in range(0,len(xs),2)]))
    print('products',sum(n for n,e in info),'max error',max(e for n,e in info))
    (folder/'added13').write_bytes(b''.join(
        (folder/f'words{x}').read_bytes() for x in xs[::2]))
