\\ PARI/GP 2.19.1, all curve inputs explicit. No database, no BSD routine.
base = ellinit([-1,0]);
target = ellinit([-1156,0]);
control = ellinit([-100,0]);
pts = [[-2,48],[-16,120]];
[space,sym] = msfromell(base,1);
frob = [0,-3;1,0];
proj = [3,0;0,-3];
convert = proj*(1-frob/3)^2;
require(ok,msg) = if(!ok,error(msg));
res(x,k) = {
  require(padicprec(x,3)>=k,"insufficient absolute precision");
  apply(a -> lift(a)%3^k,x)
};
triple(h) = [h[1,1],h[1,2],h[2,2]];
gauss(d) = sum(i=1,d,kronecker(d,i)*mseval(space,sym,[oo,i/d]));
checkcurve() = {
  my(red=ellglobalred(target));
  require(red[1]==18496 && red[2]==[1,0,0,0] && ellap(target,3)==0,"model");
  require(red[3]==16 && elltors(target)[1]==4,"local or torsion factors");
  require(ellisoncurve(target,pts)==[1,1],"points");
  require(convert==[2,6;2,-2],"basis");
  require(mseval(space,sym,[oo,0])==1/4 && gauss(136)==0,"exact symbols");
  require(gauss(40)==4 && abs(ellL1(control)/control.omega[1]-2)<1e-25,"D=40");
  require(abs(base.omega[1]/target.omega[1]-sqrt(34))<1e-25,"target period");
  require(abs(base.omega[1]/control.omega[1]-sqrt(10))<1e-25,"control period");
  require(res((1-frob/3)^(-2)*ellpadicL(base,3,16,0,0,40),10)==[4,0]~,"raw twist");
  require(res((1-frob/3)^(-2)*ellpadicL(base,3,16)-[1/4,0]~,10)==[0,0]~,"base");
};
arithmetic(n) = {
  my(h,k,F=ellpadicfrobenius(target,3,n),g=log(4+O(3^n)));
  my(r=ellpadicregulator(target,3,n,pts)~,v,u,R);
  [h,k]=ellpadicheightmatrix(target,3,n,pts);
  v=[matdet(h),matdet(h+k)-matdet(h)]~;
  require(valuation(matdet(k),3)>=14,"log square rank");
  require(valuation(F[1,1],3)>=14 && valuation(F[2,1],3)==1,"F omega");
  u=[v[1]-F[1,1]*v[2]/F[2,1],v[2]/F[2,1]]~;
  require(res((u-r)/9,10)==[0,0]~,"regulator transformation");
  R=convert*r/g^2;
  [res(triple(h),14),res(triple(-k),14),res(v~,14),res([F[2,1]/3],10)[1],res(r~/9,10),res(R~,10)]
};
analytic(n) = {
  my(g=log(4+O(3^n)),deriv,mp,mu,series2,A);
  for(j=0,1,require(res(ellpadicL(base,3,n,0,j,136),10)==[0,0]~,"lower derivatives"));
  deriv=ellpadicL(base,3,n,0,2,136);
  mp=mspadicinit(space,3,n,1);
  mu=mspadicmoments(mp,sym,136);
  series2=apply(s -> polcoef(s,2),mspadicseries(mu))~;
  \\ The two divisors 2 are the Taylor factorial and the twist period factor.
  A=proj*deriv/(2*g^2*2);
  require(res(A-proj*series2/2,10)==[0,0]~,"series/derivative");
  res(A~,10)
};
run() = {
  my(a,b);
  checkcurve();
  a=arithmetic(18);
  require(a==arithmetic(26),"arithmetic precision replay");
  b=analytic(18);
  require(b==analytic(26),"analytic precision replay");
  print([a,b])
};
run();
