read("research/signed/retention/retention.gp");
small19=prod(i=1,primepi(167),prime(i));
L19=List();
{forprime(p=47,167,
  my(R=lift(polrootsmod(B(x),p)));
  for(j=1,#R,listput(L19,[p,R[j],column(p,R[j])])));}
U19=[column(11,4),column(23,5)];
scan19(k,n,h)={
 my(P=Map());
 for(i=1,#L19,for(j=i+1,#L19,
   my(b=L19[i][1],c=L19[j][1],r=L19[i][2],s=L19[j][2]);
   if(b==c,next);
   my(Z=23*b*c,d=h*11*Z);
   my(m0=lift(chinese([Mod(0,h),Mod(4*n,11),Mod(5*n,23),Mod(n*r,b),Mod(n*s,c)])));
   m0+=d*ceil((6*n-m0)/d);
   my(V=concat(U19,[L19[i][3],L19[j][3]]));
   my(M=Mod(matrix(4,4,a,l,obstruct(V[a],V[l][1])),3),rank=matrank(M));
   my(S=M[3..4,3..4]-M[3..4,1..2]*M[1..2,1..2]^-1*M[1..2,3..4]);
   need(rank==2+2*(S[2,1]!=0),"rank");
   my(N=[0,0],J=[0,0],hits=[0,0]);
   forstep(m=m0,20000000000,d,
     my(p=(27*m^8-18*m^4*n^4+24*m^2*n^6-n^8)/11);
     my(q=(243*m^8-648*m^6*n^2+54*m^4*n^4-n^8)/Z,l=1+(m>3000000000));
     need(denominator(p*q)==1 && min(p,q)>167,"range");
     N[l]++;J[l]+=1/(log(p)*log(q));
     if(gcd(p*q,small19)!=1 || !ispseudoprime(q) || !ispseudoprime(p),next);
     need(isprime(p) && isprime(q) && p!=q && gcd(m,n)==1 && valuation(p-1,3)==k+1,"prime hit");
     need(!mapisdefined(P,m),"duplicate");mapput(P,m,1);hits[l]++);
   print("ROW,",n,",",b,",",c,",",r,",",s,",",rank,",",N[1],",",J[1],",",hits[1],",",vecsum(N),",",vecsum(J),",",vecsum(hits))));
 need(#P==if(k==1,706,219),"total")
};
scan19(1,13,6);
scan19(2,103,18);
quit
