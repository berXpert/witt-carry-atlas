from tally import *
import math
def trans(q,b):
 if q=='Z':return ('Z',1) if b==0 else (b,2)
 if isinstance(q,tuple):
  if not b:return ('Z',1) if q[1] else (None,None)
  return (q[1],1.5) if q[1] else (0,None)
 if not b:return ('Z',1)
 n=(q-b)%3
 return (('temp',n),2 if n else None)
if __name__=='__main__':
 d=read(sys.argv[1]);n=max(map(len,d))
 seeds=['0']+[w+'00' for w,a in d.items() if len(w)==8 and len(set(scales(a)))>1]
 for st in seeds:
  if st not in d:continue
  base=d[st]
  c=[0,0]
  def walk(w,q,x,strict):
   c[0]+=1;c[1]+=int(strict)
   assert d[w]==tuple(y*x for y in base),(w,q,x,base,d[w])
   if len(w)==n:return
   for a in range(3):
    v,f=trans(q,a)
    if v==None:continue
    if f:walk(w+str(a),v,x*f,strict)
    elif len(w)+2<=n:
     for b in '12':walk(w+str(a)+b,0,x*3,False)
  walk(st,'Z',1,True);print(c)
