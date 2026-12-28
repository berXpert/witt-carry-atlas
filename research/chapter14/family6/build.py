"""Use the C14.96 block and timing driver unchanged for both policies."""
from pathlib import Path
import sys

def tagged(base, override):
    first = base.index("coefficient(E,M,F)={")
    end = base.index("generate(E,M,lo,hi,units)={")
    assert base.count("traces=0;\n  V=generate") == 1
    return (base[:first]+override+base[end:]).replace(
        "traces=0;\n  V=generate","traces=0;tags=vector(131071);\n  V=generate")

if __name__=="__main__":
    Path(sys.argv[2]).write_text(tagged(Path(sys.argv[1]).read_text(),
                                        Path(__file__).with_name("tagged.gp").read_text()))
