"""At the sole stopped cutoff include the missing X term and tied corrections."""
from pathlib import Path
exec(Path('../cost33/wide.py').read_text().split('body=')[0])
helper=helper.replace('if(trace)','if(false)')
program=Path('scan.py').read_text()
program=program.replace("source=source.replace",'''body=body.replace("if(tail[41]=='0')","assert(tail[41]=='1' && cut==531441);if(true)").replace("int end=tail[41]=='1'?cut:2*cut;","int end=cut+1;").replace('if(t<729)','if(t<=729)')
body=body.replace("counts[{d,cut,-1}]", "counts[{prefix,std::stoi(original.substr(0,4)),-1}]")
source=source.replace("Path('../cost30/plus.inc').read_text().split('    void test')[0]",'helper')
source=source.replace''',1)
exec(program)
