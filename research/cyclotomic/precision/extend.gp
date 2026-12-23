\\ E34 at 3, least positive real period, Pollack signs. Run from repo root.
base = ellinit([-1,0]);
target = ellinit([-1156,0]);
pts = [[-2,48],[-16,120]];
k = 24;
trits(v) = {
  if(padicprec(v,3)<k || valuation(v,3)<0,error("insufficient integral precision"));
  apply(x -> lift(x)%3^k,v)
};
trial(n) = {
  my(g=log(4+O(3^n)),a,r);
  r=[2,6;2,-2]*ellpadicregulator(target,3,n,pts)~/g^2;
  a=[3,0;0,-3]*ellpadicL(base,3,n,0,2,136)/(4*g^2);
  [trits(a~), trits(r~)]
};
run() = {
  my(u=trial(32),v=trial(40));
  if(u!=v,error("precision instability"));
  print(u)
};
run();
