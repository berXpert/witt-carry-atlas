"""Separate the contributions at the last unprefixed boundary hit."""
from pathlib import Path
import sys
assert sys.argv[3]=='1'
body=Path('middle.inc').read_text().replace('counts[{d,k>=cut?cut:0,k}]++;','''if(cut==531441 && k==1060695) {
                    int c=tail[47]-48;
                    counts[{c,(v+3-c)%3,v%3}]++;
                }''')
exec(Path('scan.py').read_text().replace("Path('middle.inc').read_text()",'body'))
