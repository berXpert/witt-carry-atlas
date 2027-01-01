import numpy as np
k=250
h='1'+'2211'*81
w=(2*h)[1:]+'1'
def mono(x,y):
 b=1
 for j in range(0,len(w)*3,2):
  a=int(w[j%650]);c=int(w[(j+1)%650]);b=(b-a)%3
  f=np.r_[0,((a-c*b*b)*x+c*b*y)[:-1]]
  x,y=(x+f)%3,(y+b*f)%3
 assert b==1
 return x,y
one=np.zeros(k,dtype=int);one[0]=1
a,c=mono(one,one*0);b,d=mono(one*0,one)
disc=(np.convolve(a-d,a-d)+4*np.convolve(b,c))[:k]%3
assert np.flatnonzero(c)[0]==82 and np.flatnonzero(disc)[0]==2
for u in [a,b,c,d,disc]:
 t=np.flatnonzero(u);print(t[:6],u[t[:6]])
