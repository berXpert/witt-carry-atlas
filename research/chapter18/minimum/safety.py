"""Screen exceptional zero edges at all first depths through 81."""
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
from scan import DEPTH, tools

if not __debug__:
    raise RuntimeError("enable assertions")
graph = [tuple(map(int,line.split())) for line in tools["TABLE"].read_text().splitlines()]
limits = set()
margins = []
for p,e,_,a,b in graph:
    if p % 2 or p > 81 or e != 2*p:
        continue
    for j in (a,b):
        if graph[j][:2] != (3*p,3*p):
            continue
        t = graph[graph[j][2]][0]
        if t == 244:
            limits.add(p)
        else:
            margins.append(9*p - 2*t)
assert min(margins) > 0 and limits == {64,72,80}
print("exact tests", len(margins), "min margin", min(margins), flush=True)
with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "rows.hpp").write_text(tools["header"]("359"))
    (root / "safety.cpp").write_text(r'''
#include "walk.hpp"
set<pair<int,int>> passed;
bool terminal(int i, int b) {
    int d = g[i][0];
    return b == 0 && (d == 192 || d == 216 || d == 240)
        && g[i][1] == d && g[g[i][2]][0] == 244;
}
void inspect(Req& q, const State&, const State&, int d, int x, int) {
    assert(2*x < 3*d);
    q[0] = max(q[0], x);
    q[1] = max(q[1], x);
    passed.insert({d/3,x});
}
int main() {
    traverse();
    for(auto [p,t]:passed) cout << p << " " << t << endl;
}
''')
    exe = root / "safety"
    run(["c++","-std=c++17","-O3","-DEX=5","-DSCALE=0","-I",root,"-I",DEPTH,
         root / "safety.cpp","-o",exe],check=True)
    with tools["TABLE"].open() as table:
        run([exe],stdin=table,check=True)
