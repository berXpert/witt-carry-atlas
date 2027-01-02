from real import *
rng=np.random.default_rng(389)
for n in (37,401,8001,8401):
 r=Ring(n)
 x=rng.integers(3,size=r.one.shape,dtype=np.int32)
 r.B=x[:,:,0].copy()
 assert np.array_equal(r.cube(x),r.mul(x,r.mul(x,x)))
 print('cube by multiplication',n)
