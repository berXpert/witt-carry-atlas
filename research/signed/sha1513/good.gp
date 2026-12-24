\\ Direct twisted modular-symbol check of good odd primes up to 31.
default(recover,0);
require(ok,s)=if(!ok,error(s));
D=1513;
[M,f]=msfromell(ellinit([-1,0]),1);
u=select(i->gcd(i,D)==1,[1..D]);
r=apply(i->i/D,u);
chi=apply(i->kronecker(D,i),u);
symbol(z)=sum(i=1,#r,chi[i]*mseval(M,f,[oo,z+r[i]]));
require(mseval(M,f,[oo,0])==1/4 && symbol(0)==0,"period or central zero");
test(p,n)={
  my(h=p^n,b=h*p,L=Mod((1+p)^(p-1),b),w,j,s,mom=[0,0,0]);
  for(a=1,b\2,if(a%p,
    w=(lift(Mod(a,b)^(p-1))-1)/p;
    j=(-w)%p;
    for(k=2,n,
      my(cands=select(t->lift(L^(j+t*p^(k-1))-Mod(a,b)^(p-1))%p^(k+1)==0,[0..p-1]));
      require(#cands==1,"unique digit");
      j+=cands[1]*p^(k-1)
    );
    require(L^j==Mod(a,b)^(p-1),"exponent");
    s=symbol(a/b);
    mom+=s*[1,j,binomial(j,2)]
  ));
  require(mom[1]==0 && valuation(mom[2],p)>=n,"lower moments");
  print(p," ",n," ",lift(Mod(mom[3],h)))
};
forprime(p=3,31,if(D%p,test(p,1)));
for(n=2,4,test(5,n));
quit
