import itertools
def mul(x,y):return tuple(sum(x[i+k]*y[j+2*k] for k in range(2))%3 for i in [0,2] for j in [0,1])
def adj(x):a,b,c,d=x;return d,-b,-c,a
def m(w,z):
 b=1;t=(1,0,0,1)
 for a,c in zip(map(int,w[::2]),map(int,w[1::2])):
  b=(b-a)%3;l=a-c*b*b;t=mul((1+z*l,z*c*b,z*b*l,1+z*c*b*b),t)
 return b,t
def slope(t):
 for a,b in [t[::2],t[1::2]]:
  if a or b:return a*b%3 if a else 3
for n in [2,3,4]:
 for z in [1,2]:
  s={}
  for w in map(''.join,itertools.product('12',repeat=2*n)):
   b,t=m(w,z)
   if b==1 and any(t):s.setdefault((slope(t),slope(adj(t))),w)
  print(n,z,s)
