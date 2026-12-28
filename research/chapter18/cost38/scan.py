"""Use two more correction slots and 64-bit counts on the larger scan."""
from pathlib import Path
src=Path('../cost36/scan.py').read_text().replace("14348907","43046721").replace("substr(60)","substr(62)")
src=src.replace('exec(source)', '''
body=body.replace('pos[18],err[17]','pos[20],err[19]').replace('j<17','j<19').replace('tail[59]', 'tail[61]').replace('start<16','start<19')
source=source.replace('int,int,int>,int>','int,int,int>,long long>').replace('int sum=0','long long sum=0')
exec(source)
''')
exec(src)
