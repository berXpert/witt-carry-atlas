"""Log Y stops by zero count, one file per input state."""
from pathlib import Path
import sys

# Apply the scan generator, then instrument its C++ output.
exec(Path('scan.py').read_text().split('exec(src)')[0])
exec(src[:src.rindex('exec(source)')])
i=source.index('with TemporaryDirectory()')
exec(source[:i])
for a,b in [
    ('    Counts counts;', '    Counts counts; std::ofstream logfile;'),
    ('r.trace=z==0;', 'r.trace=z==0; r.logfile.open(std::string(argv[3])+"/"+std::to_string(z)); assert(r.logfile);'),
    ('assert(argc==3);','assert(argc==4);'),
    ('counts[{d,cut,-1}]','logfile<<prefix<<" "<<original<<" "<<cut<<std::endl;counts[{d,cut,-1}]')
]:
    assert a in src,a
    src=src.replace(a,b)
exec(source[i:].replace('sys.argv[1],sys.argv[3]', 'sys.argv[1],sys.argv[3],sys.argv[4]'))
