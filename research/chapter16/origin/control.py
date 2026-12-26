"""Direct flag versus numeric outputs. One word at a time for decoding."""
from measure import *
A=responses(5).T.astype('int16')
Y=flag(5)
if len(sys.argv)>2:
    np.savetxt(sys.argv[2],np.column_stack([Y,A]),fmt='%d')
for degrees in [[716,712,696,644,484],[716,712,696,644,484,473,638,688],[716,705,696,641,484,473,635]]:
    X=A[:,degrees]
    P=(X[Y==0,None,:]!=X[None,Y==1,:]).sum(axis=2)
    print(degrees,'distinct',len(set(map(tuple,X))),'flag distance',P.min(),'pairs below two',int((P<2).sum()),'ranks',ranks(X,5))
    if len(degrees)==8:assert all(len(set(map(tuple,np.delete(X,i,axis=1))))==243 for i in range(8))
for n in (11,12):
    flagcost=np.log2(ranks(flag(n),n)).sum()
    print(n,'direct line',round(flagcost,6),'full line',round(n*(n+1)/2*np.log2(3),6))
