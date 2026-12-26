"""Generate rows in word order with integral ghost arithmetic."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
D=Path(__file__).resolve().parents[2]/"chapter16"
with TemporaryDirectory() as t:
    s=(D/'ancestry/scan.cpp').read_text()
    s=s[:s.index('void visit(')]+'vector<string> rows;\n'+s[s.index('void visit('):]
    s=s[:s.index('    const P& a=s[0]')]+"""
    for(int i=2;i<cap;i++) rows[w]+=char('0'+s[0][i]%3);
}
"""+s[s.index('int main('):]
    s=s.replace('n+2;i++','n+1;i++').replace('out.resize(p3[n]);','rows.resize(p3[n]); out.resize(p3[n]);').replace('cap=128','cap=1152')
    s=s[:s.index('    }\n    for(auto r:out)')]+r"""
        break;
    }
    for(auto& row:rows) cout<<row<<"\n";
}
"""
    (Path(t)/'rows.cpp').write_text(s)
    subprocess.run(['g++','-std=c++17','-O3','-fopenmp',t+'/rows.cpp','-lgmpxx','-lgmp','-o',t+'/rows'],check=True)
    subprocess.run([t+'/rows','12'],check=True)

