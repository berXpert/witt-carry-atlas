"""Run a fresh GP for each policy and report child wall time and peak RSS."""
from contextlib import redirect_stdout
from io import StringIO
from json import loads
from runpy import run_path
from tempfile import TemporaryDirectory

from pathlib import Path
import os
import sys
import time

def run(gp, source, log):
    start = time.monotonic()
    with source.open("rb") as inp, log.open("wb") as out:
        pid = os.posix_spawn(gp, [gp, "-fq", "-s", "1024M"], os.environ,
                             file_actions=[(os.POSIX_SPAWN_DUP2, inp.fileno(), 0),
                                           (os.POSIX_SPAWN_DUP2, out.fileno(), 1),
                                           (os.POSIX_SPAWN_DUP2, out.fileno(), 2)])
        _, status, usage = os.wait4(pid, 0)
    elapsed = time.monotonic()-start
    if status:
        raise RuntimeError(log.read_text()[-1200:])
    size = usage.ru_maxrss / (1024**2 if sys.platform=="darwin" else 1024)
    print(f"{source.stem}: {elapsed:.2f} seconds, peak RSS {size:.2f} MiB", flush=True)

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
source = (root/"family5/segmented.gp").read_text().split("stream(8533889")[0]
source += (root/"family7/tile.gp").read_text()
J = 14606410497
large = (8533889103720620666,-2030715,1025324429728,2,J,128,1)
cases = [
    (602329208,66060,-92666032,2,98170,80,0,7951770,7951770),
    (232530200,301500,-12569200,3,60996,80,0,14822028,14822028),
    (*large,81*J,2**21),
    (*large,27*J+50003,2**21),
]

def verify(folder):
    rows = []
    for i,args in enumerate(cases):
        for grouped in (0,1):
            lines = (folder/f"p{i}{grouped}.out").read_text().splitlines()
            stats, low, high = map(loads, lines)
            m, top, length, calls, pending, distinct, ms = stats
            assert (m,top,length) == (args[0],*args[-2:])
            print("M, top, length, calls, pending, groups, ms",*stats)
            if not grouped:
                assert pending == distinct == 0
                baseline = calls, low, high
            else:
                assert pending > distinct > 0
                assert baseline == (calls+pending-distinct,low,high)
                if i < 2:
                    rows.extend([low,high])
                else:
                    assert any(high[-1]) and bool(any(low[-1])) == (i == 3)
    with redirect_stdout(StringIO()):
        prior = run_path(str(root/"family3/moment.py"))
    assert rows == prior["records"][2:]
    assert [prior["control"](*row,*prior["models"][row[0]],prior["targets"][row[0]])
            for row in rows] == [1,1,2,0]
    print("All paired states, call counts, archived controls and trits agree.")

if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for i,args in enumerate(cases):
            for grouped in (0,1):
                path = folder/f"p{i}{grouped}.gp"
                path.write_text(source+"trial("+",".join(map(str,(*args,grouped)))+");\nquit\n")
                run(sys.argv[1],path,path.with_suffix(".out"))
        verify(folder)
