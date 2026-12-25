from itertools import product

def forecast():
    for root,hits in [('1222022011122',{'0201','2201','2211'}),('1222022012201',{'0201'})]:
        for tail in product('012',repeat=4):
            w=''.join(tail)
            yield root+w, int(w in hits)

if __name__=='__main__':
    for w,v in forecast():
        print(w,v)
