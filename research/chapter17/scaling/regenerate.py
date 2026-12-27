"""Recompute the input tables in a new scratch directory and verify their contents."""
from pathlib import Path
import tempfile,subprocess,sys,hashlib
from pack import pack
here=Path(__file__).resolve().parent
src=here.parent
dest=Path(sys.argv[1]).resolve()
dest.mkdir()
import gzip
expected=dict(line.split() for line in (here/'ledgers.sha256').read_text().splitlines())
def source(path,sha):
    b=(src/path).read_bytes()
    assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==sha, path
    return b.decode()
with tempfile.TemporaryDirectory() as temp:
    d=Path(temp)
    p=d/'chapter17'/'localization'
    p.mkdir(parents=True)
    q=d/'chapter16'/'ancestry'
    q.mkdir(parents=True)
    (q/'scan.cpp').write_text(source('../chapter16/ancestry/scan.cpp','cc566d7d6b913064cb3ae77b9e8ab29cefcdc917'))
    (p/'seed.cpp').write_text(source('localization/seed.cpp','036edd56084242374e865bcbd38d1e2b65fe9a1e').replace('n==8||','n==6||n==8||'))
    source('twenty/census.cpp','62fb90515c3b0c87c551e7c7597915be7f1aa50e')
    def run(*args,**kw):subprocess.run(args,check=True,cwd=d,**kw)
    run('g++','-O3','-std=c++17',p/'seed.cpp','-lgmpxx','-lgmp','-o','seeds')
    run('g++','-O3','-std=c++17','-I',src,here/'extract.cpp','-o','extract')
    for n in range(6,21,2):
        s=n if n<=12 else n-6
        f=d/f's{s}'
        if not f.exists():
            with f.open('wb') as out:run('./seeds',str(s),stdout=out)
        with f.open('rb') as inp:run('./extract',str(n),f'all{n}',stdin=inp)
        pack(n,d,dest)
    for f in dest.iterdir():
        raw=f.read_bytes()
        if f.suffix=='.gz':raw=gzip.decompress(raw)
        assert hashlib.sha256(raw).hexdigest()==expected.pop(f.name), f
    assert not expected
    print('All eight projections and all stored contextual columns agree.')
