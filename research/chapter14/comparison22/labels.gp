read("research/signed/retention/retention.gp");
pairs22()={
 my(T=List(),F0=[column(11,4),column(23,5)]);
 forprime(p=47,167,
   my(Ra=lift(polrootsmod(A(x),p)),Rb=lift(polrootsmod(B(x),p)));
   need(#Ra==#Rb,"root counts");
   for(i=1,#Rb,
     my(r=Rb[i],s=lift(1/Mod(3*r,p)));
     need(setsearch(Set(Ra),s)>0,"reciprocal root");
     listput(T,[p,r,[column(p,r),column(p,s)]])));
 my(N=0);
 for(i=1,#T,for(j=i+1,#T,
   my(b=T[i],c=T[j],rank=0);
   if(b[1]==c[1],next);
   for(s=1,2,for(t=1,2,
     my(D=concat(F0,[b[3][s],c[3][t]]));
     my(M=Mod(matrix(4,4,h,l,obstruct(D[h],D[l][1])),3));
     if(!rank,rank=matrank(M));
     need(rank==matrank(M) && (rank==2 || rank==4),"side invariance")));
   print("LABEL,",b[1],",",c[1],",",b[2],",",c[2],",",rank);
   N++));
 need(N==196,"history count")
};
pairs22();
quit
