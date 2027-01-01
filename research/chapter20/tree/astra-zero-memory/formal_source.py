"""Emit a one-input variant of the chapter ghost replay, starting at [x].

Compile the output separately and use arguments 13 0 0. No repository
file is edited. At ghost index i the suffix sum of shifts of [x] has
ghost x**(3**i) + 3 times the preceding ghost. Offset once for long.cpp.
"""

from pathlib import Path

source = (Path(__file__).resolve().parents[1] / "replay/long.cpp").read_text()
start = source.index("H start(int a){")
end = source.index("H step(", start)
source = (
    source[:start]
    + """H start(int){
 H h(N+1,V(K));
 for(int i=1;i<=N;i++){
   for(int k=0;k<K;k++)h[i][k]=3*h[i-1][k]%M;
   if(Q[i-1]<K)h[i][Q[i-1]]+=3;
 }
 return h;
}
"""
    + source[end:]
)
assert source.count("2*(argc-3)") == 2
print(source.replace("2*(argc-3)", "(argc-3)"), end="")
