"""Write a temporary binary coefficient table in lexicographic order."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'capacity'))
from check import packed
if __name__=='__main__':
    Path(sys.argv[1]).write_bytes(b''.join(packed(11)))
