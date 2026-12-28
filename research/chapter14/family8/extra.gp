default(recover,0);
search(k,cap)={
  my(L=3,n=1,d,m=0);
  for(i=1,k,
    while((n^8+11)%(3*L),n+=L);
    L*=3);
  while(gcd(n,506)>1,n+=L);
  d=2*3^((k+1)\2);
  while((m-4*n)%11 || (m-5*n)%23,m+=d);
  d*=253;
  m+=d*ceil((6*n-m)/d);
  for(j=0,cap,
    my(u=m+j*d);
    if(gcd(u,n)>1,next);
    my(p=(27*u^8-18*u^4*n^4+24*u^2*n^6-n^8)/11,
       q=(243*u^8-648*u^6*n^2+54*u^4*n^4-n^8)/23);
    if(!ispseudoprime(p) || !ispseudoprime(q),next);
    if(!isprime(p) || !isprime(q),next);
    if(u<6*n || u%6 || gcd(n,253)>1 || (p-1)%L || #Set([11,23,p,q])!=4,error("premises"));
    my(h=2+3^(valuation(p^2-1,3)-1)+3^(valuation(q^2-1,3)-1));
    print([k,j,u,n,h]);return());
  error("no hit")
};
search(60,100000);
quit
