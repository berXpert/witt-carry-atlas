\\ Exact orbit polynomials over Q(sqrt(17)), then coefficients modulo 243.
coords(q)={
  my(h=liftall(q));
  vector(2,i,lift(Mod(polcoef(h,i-1,y),243)))
};
run()={
  my(E=ellinit([-1156,0]),f=elldivpol(E,17),K=nfinit(y^2-17));
  my(a=nffactor(K,f),v=ellxn(E,4));
  if(apply(poldegree,a[,1])!=[16,64,64]~ || a[,2]!=[1,1,1]~,error("degrees"));
  if(poldegree(gcd(f,v[1]+x*v[2]))!=16,error("CM eigenlines"));
  if(subst(liftall(a[2,1]),y,-y)!=liftall(a[3,1]),error("conjugacy"));
  if(polcoef(a[2,1],64)!=1,error("monic"));
  print(apply(coords,Vecrev(a[2,1])));
  print(Vecrev(elldivpol(E,5)));
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
