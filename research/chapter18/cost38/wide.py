"""Read the extra row-15 term on every tied wide X input."""
from pathlib import Path
exec(Path('../cost33/wide.py').read_text().split('body=')[0])
helper=helper.replace('if(trace)','if(false)')
exec(Path('scan.py').read_text().split('exec(src)')[0])
program=src
program=program[:program.rindex('exec(source)')]+"""
body=body.replace("if(tail[41]=='0')","assert(tail[41]=='1');if(true)").replace("int end=tail[41]=='1'?cut:2*cut;","int end=cut+1;").replace('if(t<729)','if(t<=729)')
body=body.replace("counts[{d,cut,-1}]", "counts[{prefix,std::stoi(original.substr(0,4)),-cut}]")
source=source.replace("Path('../cost30/plus.inc').read_text().split('    void test')[0]",'helper')
exec(source)
"""
exec(program)
