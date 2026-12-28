read("research/signed/retention/retention.gp");
control(k,j,m0,D,n)={
 my(s=(m0+D*j)/n,p=n^8*A(s)/11,f=factor(n^8*B(s)/23,30000),P=concat([11,23,p],Vec(f[,1])));
 need(#Set(P)==8 && #P==8 && vecmin(apply(isprime,P)) && n^8*B(s)==23*vecprod(Vec(f[,1])),"support");
 my(N=Mod(obmat(P,s),3),S=N[4..7,4..7]-N[4..7,1..2]*N[1..2,1..2]^-1*N[1..2,4..7]);
 my(a=S[4,3],b=S[4,1]*S[2,3]/S[2,1],c=S[4,2]*S[1,3]/S[1,2]);
 need(matrank(N)==2+matrank(S) && matrank(S)==2+2*(a-b-c!=0),"rank");
 print([k,j]," reduced ",lift(S)," terms and reduced rank ",lift([a,b,c,matrank(S)]));
 for(t=0,15,
   my(r=vector(4,i,1+bittest(t,i-1)),M=matdiagonal(r)*S);
   if(M[1,2]==1 && M+M~==0,print("row factors ",r," normalized ",lift(M));return())
 );
 error("no row normalization")
};
control(30,11295,870361680596814,7260546942,145060233022075);
control(3,11086,3672,4554,49);
