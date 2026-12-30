"""Regenerate the two held-out tables in an empty scratch area with ./scan."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess


def run(job):
    n, i = job
    length = 3**(n-4)
    name = f'{n}-{i:02d}'
    with open(name, 'xb') as out:
        result = subprocess.run(['./scan', str(n), str(i*length), str((i+1)*length)],
                                stdout=out, stderr=subprocess.PIPE, check=True)
    print(result.stderr.decode(), end='', flush=True)
    assert Path(name).stat().st_size == length*6


if __name__ == '__main__':
    assert __debug__ and Path('scan').is_file()
    with ThreadPoolExecutor(8) as pool:
        for n in (10, 11):
            list(pool.map(run, [(n, i) for i in range(27)]))
            with open(f'{n}.txt', 'xb') as table:
                for i in range(27):
                    table.write(Path(f'{n}-{i:02d}').read_bytes())
