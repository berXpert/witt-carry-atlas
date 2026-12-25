"""Apply each fixed cover to the six internal-zero endings at 19."""
from forecast import alerts
suffixes=['11122','11222','12201','21102','22111','22211']
def test():
    a,b=alerts(False,19),alerts(True,19)
    roots=sorted({w[:-5] for w in a|b if w.endswith('022011122')})
    for r in roots:
        for s in suffixes:
            print(r+s,int(r+s in a),int(r+s in b))
if __name__=='__main__':test()
