"""Read all controls through the four forms and the saved two trits."""
import json
from pathlib import Path
from fractions import Fraction
import numpy as np
import sys
from linear import observe
from lookup import decode

table = json.loads(Path(__file__).with_name('table.json').read_text())
rows = np.fromfile(sys.argv[1],dtype='uint8').reshape(320,512,648)


def answer(z,w):
    row = rows[z,int(w[:9].translate(str.maketrans('12','01')),2)]
    key = observe(bytes(162)+row[:93].tobytes(),bytes(324)+row[324:417].tobytes())
    return decode(table[key],w[9:])[:2]


if not __debug__:
    raise RuntimeError('enable assertions')
for z,p,r,c in [(0,'11122',2,2),(0,'12211',3,1),(1,'12211',2,1)]:
    assert answer(z,p+'1112211221212111')==(Fraction(r,81),c)
for w,c in [('1211111121222',2),('1211112121222',1),
            ('2122221212111',1),('2122222212111',2)]:
    assert all(answer(z,w)==(Fraction(27,729),c) for z in range(320))
for w,r in [('121211212222111',27),('121221212222111',51),
            ('11121112112121222',459),('11121122112121222',243)]:
    assert answer(0,w)[0]==Fraction(r,3**(len(w)//2))
print('K5 triple, D6 thirteen-unit signs and D5 sharp pairs agree')
