\\ Independent level-32 PARI symbols, grouped by powers times tame lifts.
[M,sym]=msfromell(ellinit([-1,0]),1);
U=select(a->gcd(a,136)==1,[1..135]);
chi=apply(a->kronecker(136,a),U);
row(t)=sum(i=1,#U,4*chi[i]*mseval(M,sym,[oo,t+U[i]/136]));
second(p)={
  my(n=p^2,b=p^3,g=Mod(1+p,b),mu=vector((p-1)/2,i,Mod(i,b)^n));
  my(v=vector(n,j,sum(i=1,#mu,row(lift(mu[i]*g^(j-1))/b))));
  my(t=sum(j=1,n,(j-1)*v[j]),u=sum(j=1,n,binomial(j-1,2)*v[j]));
  if(vecsum(v)!=0 || t%n!=0,error("lower moments"));
  print(p," ",t," ",u," ",lift(Mod(u/8,n)));
};
iferr(second(19);second(61),E,print(E);quit(1));
quit(0);
