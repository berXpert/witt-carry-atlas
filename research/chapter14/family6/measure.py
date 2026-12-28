"""Run a fresh GP for each policy and report child wall time and peak RSS."""
from pathlib import Path
import os
import sys
import time

def run(gp, source, log):
    start = time.monotonic()
    with source.open("rb") as inp, log.open("wb") as out:
        pid = os.posix_spawn(gp, [gp, "-fq", "-s", "256M"], os.environ,
                             file_actions=[(os.POSIX_SPAWN_DUP2, inp.fileno(), 0),
                                           (os.POSIX_SPAWN_DUP2, out.fileno(), 1),
                                           (os.POSIX_SPAWN_DUP2, out.fileno(), 2)])
        _, status, usage = os.wait4(pid, 0)
    elapsed = time.monotonic()-start
    if status:
        raise RuntimeError(log.read_text()[-1200:])
    size = usage.ru_maxrss / (1024**2 if sys.platform=="darwin" else 1024)
    print(f"{source.stem}: {elapsed:.2f} seconds, peak RSS {size:.2f} MiB", flush=True)

if __name__ == "__main__":
    run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
