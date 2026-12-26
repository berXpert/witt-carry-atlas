from pathlib import Path
import subprocess

def build(source,tmp):
    src=source.read_text()
    src=src[:src.index('void visit(')]+'vector<int> delay;\n'+src[src.index('void visit('):]
    src=src[:src.index('    const P& a=s[0]')]+'''    int b=delay[w],a=3-b;
    auto z=child(s,0);
    auto d=child(child(z,a),a);
    auto g=child(child(child(z,b),b),0);
    int p=ord(d[0]),q=ord(g[0]);
    if(p&&q)out[w]={p,q,0,0};
}
'''+src[src.index('int main('):]
    src=src.replace('for(cap=128;', '''delay.resize(p3[n]);
    for(auto& r:out) r.d=-1;
    int i,b;
    while(cin>>i>>b) {delay[i]=b; out[i].d=0;}
    for(cap=256;''').replace('i<=n+2','i<=n+5').replace('for(auto r:out) cout','for(auto r:out) if(r.d>0) cout')
    (tmp/'sample.cpp').write_text(src)
    subprocess.run(['g++','-fopenmp','-O3','-std=c++17',str(tmp/'sample.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/'sample')],check=True)
