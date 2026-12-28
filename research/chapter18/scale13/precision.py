"""Audit the reduction against direct integer ghosts on the 2048 unit prefixes."""
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import sys

here = Path(__file__).resolve().parent
source = (here / 'reduce.cpp').read_text().split('    void next(')[0] + r"""
    void next(const Row& A, const Row& B, int prefix) {
        std::cout << prefix << " ";
        for (const auto& r : {A,B}) {
            for (int j=0; j<=814; ++j) std::cout << r[j];
            std::cout << " ";
        }
        std::cout << "\n";
    }
};
int main(int argc,char** argv) {
    assert(argc==2);
    std::ifstream f(argv[1],std::ios::binary);
    Reduced r{};
    Record rec{};
    for (int k=0;k<512;k++) {
        f.read(reinterpret_cast<char*>(rec.data()),rec.size());
        assert(f);
        r.run(rec,k);
    }
}
"""


def check(ghost, folder):
    with TemporaryDirectory() as tmp:
        cpp = Path(tmp) / 'audit.cpp'
        exe = Path(tmp) / 'audit'
        cpp.write_text(source)
        run(['c++','-O3','-std=c++17','-I',here,cpp,'-o',exe],check=True)
        rows = check_output([exe,Path(folder)/'0'],text=True).splitlines()
    assert len(rows)==2048
    for i in range(0,2048,64):
        words = [''.join(str(int(b)+1) for b in format(k,'011b')) for k in range(i,i+64)]
        request = ''.join(w+' 1786 2\n' for w in words)
        exact = check_output([ghost],input=request,text=True).splitlines()
        assert len(exact)==64
        for k,line in enumerate(exact,i):
            code,R,S = rows[k].split()
            assert int(code)==k and len(R)==len(S)==815
            A,B = line.split()
            assert len(A)==len(B)==1787
            assert A[486:1139]==R[:653],k
            assert B[972:1625]==S[:653],k
            assert all(B[972+j]==S[j] for j in range(653,815) if j%3),k
            if k in (1068,1132):
                assert A[486+653]!=R[653],k
    print('2048 unprefixed words: R,S through 652 and Euler derivative of S through 814')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(*sys.argv[1:])
