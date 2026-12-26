"""Adapt the census scan to retain only unresolved groups on each pass."""
from pathlib import Path
import subprocess
import sys

def build(source, tmp):
    src = source.read_text()
    src = src[:src.index('void visit(')] + 'vector<string> rows;\n' + src[src.index('void visit('):]
    src = src[:src.index('    const P& a=s[0]')] + """
    auto& row=rows[w];
    for(int i=2;i<cap;i++) row+=char('0'+s[0][i]%3);
}
""" + src[src.index('int main('):]
    src = src.replace('n+2;i++','n+1;i++').replace('out.resize(p3[n]);','rows.resize(p3[n]); out.resize(p3[n]);')
    src = src[:src.index('    }\n    for(auto r:out)')] + r"""
        vector<int> active;
        for(int w=0;w<p3[n];w++) if(!out[w].d) active.push_back(w);
        sort(active.begin(),active.end(),[](int i,int j){return rows[i]<rows[j];});
        for(int i=0;i<int(active.size());i++){
            int w=active[i];
            if((i && rows[active[i-1]]==rows[w]) ||
               (i+1<int(active.size()) && rows[active[i+1]]==rows[w])) continue;
            out[w].d=1;
        }
        for(int w:active) if(!out[w].d) rows[w].clear();
    }
    for(auto& row:rows) cout<<row<<"\n";
}
"""
    (tmp/'rows.cpp').write_text(src)
    subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(tmp/'rows.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/'rows')],check=True)
