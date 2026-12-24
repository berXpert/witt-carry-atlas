\\ GP 2.19.1. No curve database or BSD routine.
B = ellinit([-1,0]);
[M,f] = msfromell(B,1);
require(ok,msg) = if(!ok,error(msg));
res(x,k) = {
  require(padicprec(x,3)>=k && valuation(x,3)>=0,"residue precision");
  apply(a -> lift(a)%3^k, x)
};
twisted(D,e,w,r,n) = {
  my(g=log(4+O(3^n)),proj=[3,0;0,-3*e],X);
  for(i=0,r-1,require(res(ellpadicL(B,3,n,0,i,D),10)==[0,0]~,"lower terms"));
  X=proj*ellpadicL(B,3,n,0,r,D)/(w*r!*g^r);
  require(res((X*(g/log(1/4+O(3^n)))^r)~,10)==res(((-1)^r*X)~,10),"inverse generator");
  res(X~,10)
};
arithmetic(E,pts,n) = {
  my(g=log(4+O(3^n)),F=ellpadicfrobenius(E,3,n),r=#pts);
  my(H=ellpadicregulator(E,3,n,pts)~,R=[2,6;2,-2]*H/g^r);
  my(P=if(r==1,res(ellpadicheight(E,3,n,pts[1]),14),[]));
  require(valuation(F[1,1],3)>=14 && valuation(F[2,1],3)==1,"F omega");
  require(res((R*(g/log(1/4+O(3^n)))^r)~,10)==res(((-1)^r*R)~,10),"inverse height");
  [P,res([F[2,1]/3],10)[1],res(R~,10)]
};
control(d,pts) = {
  my(E=ellinit([-d^2,0]),r=#pts,D=if(d==1,1,quaddisc(d)),w=if(D==d,1,2));
  my(e=kronecker(D,3),red=ellglobalred(E),s,A,H=[],direct=[],n=14,g=log(4+O(3^n)));
  require(red[2]==[1,0,0,0] && ellap(E,3)==0 && elltors(E)[1]==4,"model");
  require(ellrank(E)[1..2]==[r,r] && ellisoncurve(E,pts)==vector(r,i,1),"rank or points");
  require(abs(B.omega[1]/E.omega[1]-sqrt(d))<1e-25,"least period");
  s=sum(a=1,D,kronecker(D,a)*mseval(M,f,[oo,a/D]))/w;
  require(abs(ellL1(E)/E.omega[1]-s)<1e-25,"central value");
  if(r,
    H=arithmetic(E,pts,18);
    require(H==arithmetic(E,pts,22),"height precision replay")
  );
  A=twisted(D,e,w,r,18);
  require(A==twisted(D,e,w,r,22),"derivative precision replay");
  if(r==1,
    direct=res(([3,0;0,-3]*ellpadicL(E,3,n,0,1)/g)~,10);
    require(direct==A,"direct derivative")
  );
  print([d,r,D,e,red[1],red[3],4*s,H,A,direct])
};
for(i=1,4,control([1,10,58,82][i],[]));
control(5,[[-4,6]]);
control(7,[[25,120]]);
control(34,[[-2,48],[-16,120]]);
