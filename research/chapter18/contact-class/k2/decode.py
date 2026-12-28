"""Read a unit history with optional initial zeros, before the transfer."""
from fractions import Fraction
from pathlib import Path
import json
import sys

machine = json.loads(Path(__file__).with_name("signed.json").read_text())


def decode(word):
    w = word.lstrip('0')
    if len(w)<5 or len(w)%2==0 or set(w)-set('12'):
        raise ValueError("expected initial zeros then an odd number of units, at least five")
    label = int(w[:5].translate(str.maketrans('12','01')),2)+32*(w!=word)
    q = machine['start'][label]
    for i in range(5,len(w),2):
        q = machine['states'][q][1][machine['alphabet'].index(w[i:i+2])]
    out = machine['states'][q][0]
    if out is None:
        return None
    r,c = out
    return r,c,Fraction(6561+r,275562)


if __name__=='__main__':
    for word in sys.argv[1:]:
        result = decode(word)
        if result is None:
            print(word,'ineligible')
        else:
            print(word,*result)
