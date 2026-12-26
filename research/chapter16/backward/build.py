from pathlib import Path
import subprocess
def run(scan,tmp):
 s=scan.read_text()
 s=s[:s.index('    const P& a=s[0]')]+'''    out[w].d=ord(child(s,0)[0]);
}
'''+s[s.index('int main('):]
 s=s.replace('for(cap=128;', '''for(auto& r:out) r.d=-1;
    int z;
    while(cin>>z) out[z].d=0;
    for(cap=128;''').replace('for(auto r:out) cout','for(auto r:out) if(r.d>0) cout')
 (tmp/'zero.cpp').write_text(s)
 subprocess.run(['g++','-O3','-fopenmp',str(tmp/'zero.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/'zero')],check=True)
