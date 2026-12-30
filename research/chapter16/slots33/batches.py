"""Generate contiguous prefix batches with resumable data and diagnostics."""
import concurrent.futures
from pathlib import Path
import sys, subprocess, time

def run(args):
    n, a, b = args
    root = directory / f'{n}-{a:06}'
    log = root.with_suffix('.log')
    data = root.with_suffix('.txt')
    if not data.exists():
        temp = root.with_suffix('.part')
        with temp.open('wb') as out, log.open('wb') as err:
            subprocess.run([scanner, str(n), str(a), str(b)], stdout=out, stderr=err, check=True)
        temp.replace(data)
    fields = log.read_text().split()
    assert fields[:4] == [str(n), str(a), str(b), 'checks'] and fields[5] == 'worst'
    lines = data.read_bytes().splitlines()
    assert len(lines) == (b-a)//3 and all(len(r)==6 and not set(r)-set(b'012') for r in lines)
    return int(fields[4]),float(fields[6]),data

if __name__=='__main__':
    assert __debug__ and len(sys.argv) >= 5
    scanner, directory = map(lambda s: Path(s).resolve(),sys.argv[1:3])
    directory.mkdir(parents=True,exist_ok=True)
    for n in map(int,sys.argv[4:]):
        start=time.time()
        size=3**(n-1)
        step=729*3 if n>=12 else min(size,2187)
        jobs=[(n,i,i+step) for i in range(0,size,step)]
        results=[]
        with concurrent.futures.ThreadPoolExecutor(int(sys.argv[3])) as pool:
            for res in pool.map(run,jobs):
                results.append(res)
                if len(results)%8==0:
                    print(n,len(results),len(jobs),round(time.time()-start,1),flush=True)
        print(n, 'checks',sum(k for k,_,_ in results),'worst',max(e for _,e,_ in results),flush=True)
        with (directory/f'raw{n}').open('wb') as out:
            for _,_,path in results:
                out.write(path.read_bytes())
