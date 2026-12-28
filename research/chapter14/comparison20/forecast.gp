\\ Only progressions, principal ranks and logarithmic weights. No residual prime tests.
read("research/signed/retention/retention.gp");
L20=List();
{forprime(p=179,397,
  my(R=lift(polrootsmod(B(x),p)));
  for(j=1,#R,listput(L20,[p,R[j],#R,column(p,R[j])])));}
U20=[column(11,4),column(23,5)];
forecast20(n,h,base)={
 for(i=1,#L20,for(j=i+1,#L20,
   my(b=L20[i][1],c=L20[j][1],r=L20[i][2],s=L20[j][2],u=L20[i][3],v=L20[j][3]);
   if(b==c || max(u,v)!=8,next);
   my(Z=23*b*c,d=h*11*Z);
   my(m0=lift(chinese([Mod(0,h),Mod(4*n,11),Mod(5*n,23),Mod(n*r,b),Mod(n*s,c)])));
   m0+=d*ceil((6*n-m0)/d);
   my(V=concat(U20,[L20[i][4],L20[j][4]]));
   my(M=Mod(matrix(4,4,a,l,obstruct(V[a],V[l][1])),3),rank=matrank(M));
   my(S=M[3..4,3..4]-M[3..4,1..2]*M[1..2,1..2]^-1*M[1..2,3..4]);
   need(rank==2+2*(S[2,1]!=0),"rank");
   my(N=0,J=0);
   forstep(m=m0,20000000000,d,
     my(p=(27*m^8-18*m^4*n^4+24*m^2*n^6-n^8)/11);
     my(q=(243*m^8-648*m^6*n^2+54*m^4*n^4-n^8)/Z);
     need(denominator(p)==1 && denominator(q)==1 && min(p,q)>397,"range");
     N++;J+=1/(log(p)*log(q)));
   my(mu=base*J*(b-1)*(c-1)/((b-2*u)*(c-2*v)));
   print("ROW,",n,",",b,",",c,",",r,",",s,",",rank,",",u*v,",",m0,",",d,",",N,",",mu)))
};
forecast20(13,6,35.61576562720535);
forecast20(103,18,38.20914661947759);
quit
