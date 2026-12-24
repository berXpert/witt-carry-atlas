\\ Direct level-9248 real modular symbols.
run()={
  my(p=89,m=p^2,E=ellinit([-17^2,0]),M,s,v,w);
  if(ellglobalred(E)[1]!=9248 || ellap(E,p)!=10,error("curve"));
  [M,s]=msfromell(E,1);
  if(mseval(M,s,[oo,0])!=4,error("base period"));
  \\ Teichmueller representatives modulo sign, then wild generator powers.
  v=vector(p,j,sum(i=1,44,4*kronecker(i,p)*mseval(M,s,
     [oo,lift(Mod(i,m)^p*Mod(1+p,m)^(j-1))/m])));
  w=vector(3,k,sum(j=1,p,binomial(j-1,k-1)*v[j]));
  if(w!=[0,-13528,-420544],error("moments"));
  if(valuation(polresultant(polcyclo(p),Polrev(v)),p)!=2,error("norm"));
  print("E17 trace ",ellap(E,p));
  print("Tame row ",v);
  print("Moments ",w);
  print("Every primitive wild value has normalized valuation 2/88.");
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
