"""Adjust offsets in the original midpoint scanner for 21-term rows."""
from pathlib import Path
s=Path('../cost36/scan.py').read_text().replace('14348907','43046721').replace('substr(60)','substr(65)')
s=s.replace('exec(source)',"""
for a,b in [('pos[18],err[17]','pos[21],err[20]'),('j<17','j<20'),('tail[59]', 'tail[64]'),('start<16','start<20'),('tail[42+', 'tail[44+'),('tail[41]', 'tail[43]'),('tail[40]', 'tail[42]'),('start+20','start+21'),('j<20;j++)','j<21;j++)'),('tail[20+j]', 'tail[21+j]'),('tail[19+j]', 'tail[20+j]'),('2*cut','2LL*cut'),('int end','long long end'),('43046721','43046721LL'),('int pos[21],err[20]','long long pos[21]; int err[20]'),('int step=1,start=0','long long step=1; int start=0'),('index=0,linear=0','index=0; long long linear=0'),('int k=std','long long k=std')]:
    assert a in body,a
    body=body.replace(a,b)
source=source.replace('int,int,int>,int>','int,int,long long>,long long>').replace('int sum=0','long long sum=0')
exec(source)
""")
exec(s)
