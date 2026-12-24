\\ Direct PARI series test at the first rank-three sample.
default(recover,0);
[M,phi]=msfromell(ellinit([-1,0]),1);
require(ok,msg)=if(!ok,error(msg));
sample(n)={
  my(d=2605,D=quaddisc(d),e=kronecker(D,3),w=if(D==d,1,2));
  my(mp=mspadicinit(M,3,n,1),S=mspadicseries(mspadicmoments(mp,phi,D)),A);
  for(i=1,2,for(j=0,2,require(valuation(polcoef(S[i],j),3)>=10,"lower coefficients")));
  A=[3*polcoef(S[1],3),-3*e*polcoef(S[2],3)]/w;
  require(valuation(A,3)>=0 && padicprec(A,3)>=10,"precision");
  apply(x->lift(x)%59049,A)
};
A=sample(15);
require(A==sample(17),"precision replay");
data=readvec("integral.jsonl")[1];
require(data[1]==2605 && A==data[4..5],"direct series");
print("2605 cubic coefficients ",A);
quit
