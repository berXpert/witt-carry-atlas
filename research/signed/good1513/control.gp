\\ Independent checks on four boundary primes by direct PARI level-32 symbols.
default(recover,0);
[M,sym]=msfromell(ellinit([-1,0]),1);
if(mseval(M,sym,[oo,0])!=1/4,error("period"));
U=select(a->gcd(a,1513)==1,[1..1512]);
chi=apply(a->kronecker(1513,a),U);
row(t)=sum(i=1,#U,4*chi[i]*mseval(M,sym,[oo,t+U[i]/1513]));
first(p)={
  my(b=p^2,g=Mod(1+p,b),mu=vector((p-1)/2,i,Mod(i,b)^p));
  my(v=vector(p,j,sum(i=1,#mu,row(lift(mu[i]*g^(j-1))/b))));
  my(t=sum(j=1,p,(j-1)*v[j]),u=sum(j=1,p,binomial(j-1,2)*v[j]));
  if(vecsum(v)!=0 || t%p!=0,error("lower moments"));
  print(p," 1 ",t," ",u," ",lift(Mod(u/4,p)));
};
forprime(p=37,47,first(p));
quit(0);
