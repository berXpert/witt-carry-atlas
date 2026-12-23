\\ Direct level-64 real modular symbols. No external curve database.
run()={
  my(E=ellinit([-4,0]),M,s,v,w);
  if(ellglobalred(E)[1]!=64 || ellap(E,17)!=2,error("curve"));
  [M,s]=msfromell(E,1);
  if(mseval(M,s,[oo,0])!=1/2,error("base period"));
  \\ Representatives via Teichmueller lifts and powers of the generator.
  v=vector(17,j,sum(i=1,8,8*kronecker(17,i)*mseval(M,s,
       [oo,lift(Mod(i,289)^17*Mod(18,289)^(j-1))/289])));
  w=vector(3,k,sum(j=1,17,binomial(j-1,k-1)*v[j]));
  if(w!=[0,544,4712],error("moments"));
  for(h=1,16,
    if(valuation(norm(Mod(sum(j=1,17,v[j]*x^(h*(j-1))),polcyclo(17))),17)!=2,
       error("cyclotomic norm")));
  print("E2 trace ",ellap(E,17));
  print("Tame row ",v);
  print("Moments ",w);
  print("Every primitive wild value has normalized valuation 2/16.");
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
