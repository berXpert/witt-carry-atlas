"""Build a scratch copy of the integer driver that also prints the odd row."""
from pathlib import Path
import sys
source = Path(sys.argv[1]).read_text()
def edit(a,b):
    global source
    assert source.count(a)==1
    source = source.replace(a,b)
edit("8'600'000","12'754'584")
edit("    }\n    std::string out", """        if (j+1==word.size()) {
            std::string odd(rhs.size(),'0');
            for (size_t k=0;k<odd.size();++k) odd[k]+=char(rows[j].get(k));
            std::cout<<odd<<'\\n';
        }
    }
    std::string out""")
print(source)
