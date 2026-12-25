"""Exact horizons from the two certified length-eight prefixes."""
def neg(w):return w.translate(str.maketrans('12','21'))

def predictions(steps):
    for z,c,m,M in [('12211111','1',426,411),('12221121','2',423,433)]:
        r=54
        for k in range(steps+1):
            assert 7*r<min(m,M)<=max(m,M)<9*r
            yield z+c,2*k+1,3*r,m,M,M-m
            z,c=z+neg(c)+c,neg(c)
            m,M=min(3*m,16*r+m),min(3*M,16*r+M)
            r*=3

if __name__=='__main__':
    for row in predictions(5):print(*row)
