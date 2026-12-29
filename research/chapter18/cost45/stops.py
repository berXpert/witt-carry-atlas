"""Replay only possible unresolved cuts. Preserve exact row and form keys."""
from pathlib import Path
import sys
exec(Path('scan.py').read_text().split('exec(s)')[0])
exec(s[:s.rindex('exec(source)')])
i=source.index('with TemporaryDirectory()')
exec(source[:i])
for a,b in [
    ('    Counts counts;', '    Counts counts; std::ofstream logfile;'),
    ('r.trace=z==0;', 'r.trace=z==0; r.logfile.open(std::string(argv[3])+"/"+std::to_string(z)); assert(r.logfile);'),
    ('assert(argc==3);','assert(argc==4);'),
    ('counts[{d,cut,-1}]','logfile<<prefix<<" "<<original<<" "<<cut<<" -1"<<std::endl;counts[{d,cut,-1}]'),
    ('counts[{d,cut,-2}]','logfile<<prefix<<" "<<original<<" "<<cut<<" -2"<<std::endl;counts[{d,cut,-2}]')
]:
    assert a in src,a
    src=src.replace(a,b)
exec(source[i:].replace('sys.argv[1],sys.argv[3]', 'sys.argv[1],sys.argv[3],sys.argv[4]'))
