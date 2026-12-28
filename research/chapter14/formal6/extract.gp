read("research/signed/retention/retention.gp");
extract(i)={
 my(s=49906377605058492126+6450256710034331065498374*i);
 my(da=11*397*347*71,db=23*419,fa=factor(A(s)/da,30000),fb=factor(B(s)/db,30000));
 my(P=concat([11,23,397,347,71,419],concat(Vec(fa[,1]),Vec(fb[,1]))));
 need(factorback(fa)*da==A(s) && factorback(fb)*db==B(s),"products");
 need(#Set(P)==10 && #P==10 && #Vec(fa[,1])==2 && vecmin(apply(isprime,P)),"support");
 my(M=Mod(obmat(P,s),3),U=M[1..6,1..6],S=M[7..10,7..10]-M[7..10,1..6]*U^-1*M[1..6,7..10]);
 print(i," M ",lift(M));
 for(k=0,511,
   my(d=vector(10,t,if(t==1,1,1+bittest(k,t-2))),N=matdiagonal(d)*M);
   if(N+N~==0,print("scale ",d," inv ",lift(N[1..6,1..6]^-1)," S ",lift(S));return())
 );
 error("no alternating scaling")
};
extract(17306);
extract(12334);
