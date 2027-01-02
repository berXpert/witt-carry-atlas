from trace624 import *
def upgrade112(rows):
 B=Counter()
 for w in open('rem18420').read().split():
  L=paths(w);u,p=next(iter(L[19].items()));b=states[u]
  assert b[0]=='T' and b[1]==int(w[-1]),(w,u,b)
  B[u]+=1
  if rows:
   for c in '12':rows[0].setdefault(w+c+'00',set()).add(15)
 print(B)
if __name__=='__main__':upgrade112(globals().get('rows'))
