read("research/signed/retention/retention.gp");
sample(j)={
 my(n=145060233022075,m=870361680596814+7260546942*j,s=m/n);
 my(p=n^8*A(s)/11,f=factor(n^8*B(s)/23,30000),P=concat([11,23,p],Vec(f[,1])));
 need(gcd(m,n)==1 && #Set(P)==6 && #P==6 && vecmin(apply(isprime,P)),"primes");
 need(n^8*B(s)==23*vecprod(Vec(f[,1])),"product");
 my(full=Mod(obmat(P,s),3),K=[1,2,4,5],M=vecextract(full,K,K));
 my(u=M[2,3]/M[2,1],v=M[1,3]/M[1,2],z=M[4,3]-u*M[4,1]-v*M[4,2]);
 need(M[1,1]==0 && M[2,2]==0 && (z!=0)==(matdet(M)!=0),"fixed block and correction");
 print("j,b,c ",[j,P[4],P[5]]," M ",lift(M)," u,v,z,rank ",lift([u,v,z,matrank(full)]));
 for(k=0,15,
   my(d=vector(4,i,1+bittest(k,i-1)),N=matdiagonal(d)*M);
   if(N[1,2]==1 && N+N~==0,print("row factors ",d," alternating ",lift(N));return())
 );
 error("no alternating scaling")
};
sample(457);
sample(3960);
