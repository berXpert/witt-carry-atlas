"""Fresh origin prefixes. Caching is optional and local to one audit."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys

from census import trits


def specs(h):
    r = 3**(3*h-1)
    odd = '1'*(6*h-1)
    return {
        'P': (odd, 3*r),
        'T': (odd+'2', 6*r),
        'Q': (odd+'21', 12*r),
        'S': (odd+'111', 16*r),
        'V': (odd+'211', 18*r),
    }


def save(args):
    driver, folder, h, key = args
    w, cap = specs(h)[key]
    (folder/f'{h}-{key}').write_bytes(trits(driver,w,0,cap))
    return h,key,cap


if __name__ == '__main__':
    folder = Path(sys.argv[2])
    folder.mkdir(exist_ok=True)
    jobs = [(sys.argv[1],folder,h,key) for h in range(1,5) for key in specs(h)]
    with ThreadPoolExecutor(max_workers=2) as pool:
        for result in pool.map(save,jobs):
            print(*result,flush=True)
