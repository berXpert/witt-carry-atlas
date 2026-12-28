read("research/chapter14/rank21/split.gp");
sub22(M,I)=vecextract(M,I,I);
pf22(A)=A[1,2]*A[3,4]-A[1,3]*A[2,4]+A[1,4]*A[2,3];
skew22(A)={
 for(t=0,15,
  my(V=matdiagonal(vector(4,i,(-1)^bittest(t,i-1)))*A);
  if(V+V~==0,return(V))
 );error("no alternating rescaling")
};
test22()={
 my(V=List(),U=List(),seen=0);
 forprime(q=37,5000,
  if(q%9!=2 || setsearch(Set(P0),q),next);
  my(W=lift(polrootsmod(B(x),q)));
  if(!#W,next);seen++;need(#W==2,"reflection");
  my(a=column(q,W[1]),v=Mod(vector(23,i,obstruct(a,C0[i][1])),3));
  if(v*z==0,listput(V,[q,W[1]]);listput(U,a))
 );
 my(O=pairing(concat(concat(C0,[column(239,3),column(383,4)]),concat(Vec(U),[C[24]]))));
 my(I=[1..23],K=[1..25],H=[1..22],count=matrix(2,2),m=26+#V);
 need(z[23]!=0 && matrank(sub22(O,H))==22 && matrank(sub22(O,K))==24,"base and A");
 need(O[24..m-1,1..23]*z==0 && O[m,1..23]*z!=0,"radical evaluations");
 for(i=1,#V-1,for(j=i+1,#V,
  my(J=[25+i,25+j],J1=concat(I,J),J2=concat(K,J),L=concat([24,25],J));
  my(G=skew22(sub22(O,L)-vecextract(O,L,H)*sub22(O,H)^-1*vecextract(O,H,L)));
  my(r=matrank(sub22(O,J1)),t=matrank(sub22(O,J2)),marked=matrank(sub22(O,concat(J2,[m]))));
  need(r==22+matrank(G[3..4,3..4]) && t==22+matrank(G) && marked==t+2,"direct ranks");
  my(step=G[3..4,3..4]+G[1..2,3..4]~*G[1..2,1..2]^-1*G[1..2,3..4]);
  need(t==24+matrank(step) && matdet(G)==pf22(G)^2,"pivot");
  count[1+(r==24),1+(t==26)]++;
  if(i==1 && (j==2 || j==6),print("B, D, Pf, ranks ",[V[i],V[j],lift(G),lift(pf22(G)),[r,t,marked]]))
 ));
 print("eligible, killing u, table ",[seen,#V,count])
};
test22();
enum22()={
 my(bad=0);
 for(t=0,80,
  my(C=matrix(2,2,i,j,(t\3^(2*i+j-3))%3),J=[0,1;-1,0],G=Mod(matconcat([J,C;-C~,J]),3));
  need(pf22(G)==Mod(1-matdet(C),3),"Pfaffian");
  if(matrank(G)<4,bad++)
 );
 need(bad==24,"interaction count");
 print("singular cross blocks ",bad)
};
enum22();
archive22(j,pf)={
 my(F=[11,23,4518872583697,313],s=634454265637743456+6*vecprod(F)*j);
 my(T=[47,61,59,71],P=concat(F,T),a=A(s)/(11*F[3]*313*47^3*61),b=B(s)/(23*59^2*71));
 my(Q=concat(P,[a,b]));
 need(denominator(Q)==1 && #Set(Q)==10 && vecmin(apply(isprime,Q)),"archive support");
 my(M=pairing(apply(p->column(p,s%p),Q)),K=[1..4],J=[5..8]);
 my(G=sub22(M,J)-vecextract(M,J,K)*sub22(M,K)^-1*vecextract(M,K,J));
 my(raw=G);for(i=1,3,G[i,4]=-G[4,i]);need(matrank(G)==matrank(raw),"skew completion");
 need(G+G~==0 && pf22(G)==pf && G[1,3]!=0 && G[2,4]!=0,"mixed pairs");
 need(matrank(G)==4*(pf!=0)+2*(pf==0) && matrank(M)==4+matrank(G),"archive ranks");
 need(pf || (G[1,2]!=0 && G[3,4]!=0),"same sides");
 my(loss=matrix(3,3,i,l,my(L=setminus([1..10],Set([[5,6,9][i],[7,8,10][l]])));matrank(M)-matrank(sub22(M,L))));
 need(loss[2..3,]==0,"valid deletions");
 print("archive j, Pf, rank, Sel3, deletion losses ",[j,lift(pf22(G)),matrank(G),10-matrank(M),loss])
};
archive22(13361113988104642,0);
archive22(2060468364675442,2);
exact22(j,AA,BB,rank,weight)={
 my(P=concat(P0,[228049]),R=concat(R0,[83127]),d=6*vecprod(P));
 my(t=lift(chinese(concat([Mod(0,6)],vector(#P,i,Mod(R[i],P[i]))))),s=t+d*j);
 my(a=A(s)/(d/138*vecprod(AA)),b=B(s)/(23*vecprod(BB)));
 my(V=concat(P,concat(AA,BB)),Q=concat(V,[a,b]));
 need(denominator(Q)==1 && #Set(Q)==30 && vecmin(apply(isprime,V)),"prescribed primes");
 need(A(s)==d/138*vecprod(AA)*a && B(s)==23*vecprod(BB)*b,"products");
 my(ca=read(Str("research/chapter14/rank22/",j,"a.cert")),cb=read(Str("research/chapter14/rank22/",j,"b.cert")));
 need(ca[1][1]==a && cb[1][1]==b && primecertisvalid(ca) && primecertisvalid(cb),"residual primes");
 my(M=pairing(apply(p->column(p,s%p),V)),K=[1..24],J=[25..28]);
 my(G=skew22(sub22(M,J)-vecextract(M,J,K)*sub22(M,K)^-1*vecextract(M,K,J)));
 need(matrank(M)==rank && matrank(M)==24+matrank(G),"retained rank");
 need(sum(i=1,#Q,3^(valuation(Q[i]^2-1,3)-1))==weight,"weight");
 print("j, extra primes, corrected, rank, Sel3, H ",[j,AA,BB,lift(G),rank,30-rank,weight])
};
exact22(119441,[659],[59,107,2749],28,116);
exact22(163906,[443,87613],[227,511991],26,352);
