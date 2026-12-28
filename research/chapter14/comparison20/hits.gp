default(recover,0);
small20=prod(i=1,primepi(397),prime(i));
hits20=Map();
L20=List();
{forprime(p=179,397,
  my(R=lift(polrootsmod(243*x^8-648*x^6+54*x^4-1,p)));
  for(j=1,#R,listput(L20,[p,R[j],#R])));}
scan20(n,h,k)={
 for(i=1,#L20,for(j=i+1,#L20,
   my(b=L20[i][1],c=L20[j][1],r=L20[i][2],s=L20[j][2]);
   if(b==c || max(L20[i][3],L20[j][3])!=8,next);
   my(Z=23*b*c,d=h*11*Z);
   my(m0=lift(chinese([Mod(0,h),Mod(4*n,11),Mod(5*n,23),Mod(n*r,b),Mod(n*s,c)])));
   m0+=d*ceil((6*n-m0)/d);
   forstep(m=m0,20000000000,d,
     my(p=(27*m^8-18*m^4*n^4+24*m^2*n^6-n^8)/11);
     my(q=(243*m^8-648*m^6*n^2+54*m^4*n^4-n^8)/Z);
     if(gcd(p*q,small20)!=1 || !ispseudoprime(p) || !ispseudoprime(q),next);
     if(!isprime(p) || !isprime(q) || p==q || min(p,q)<=397 || gcd(m,n)!=1 || valuation(p-1,3)!=k+1,error("support"));
     if(mapisdefined(hits20,m/n),error("duplicate"));
     mapput(hits20,m/n,1);
     print(n,",",b,",",c,",",r,",",s,",",m))))
};
scan20(13,6,1);
scan20(103,18,2);
quit
