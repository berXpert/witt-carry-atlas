"""Supply the missing three-digit prefixes at X4=X5=X6=0."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

def extra():
    return [27*i for i in range(27) if i not in (0,1,3,9,19)]

def run(i):
    args = [str(scanner), '13', '3']
    for x in extra()[11*i:11*(i+1)]:
        args += [str(729*x), str(729*(x+1))]
    with (folder/f'extra{i}.log').open('wb') as log:
        result = subprocess.check_output(args,stderr=log)
    assert len(result.splitlines()) == 11*243
    return result

if __name__ == '__main__':
    scanner, folder = [Path(s).resolve() for s in sys.argv[1:]]
    with ThreadPoolExecutor(max_workers=2) as pool:
        (folder/'extra13').write_bytes(b''.join(pool.map(run,range(2))))
