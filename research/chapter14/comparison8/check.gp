default(recover,0);
need(ok,msg)=if(!ok,error(msg));
A(m,n)=27*m^8-18*m^4*n^4+24*m^2*n^6-n^8;
B(m,n)=243*m^8-648*m^6*n^2+54*m^4*n^4-n^8;
progression(k,exact)={
  my(L=3^(k+1),M=if(exact,3*L,L),u=if(exact,L-11,-11));
  my(n=lift(Mod(u,M)^lift(1/Mod(8,M/3))));
  while(gcd(n,506)!=1,n+=M);
  my(step=2*3^((k+1+exact)\2),d=253*step);
  my(r=lift(chinese([Mod(0,step),Mod(4*n,11),Mod(5*n,23)])),m=r+d*ceil((6*n-r)/d));
  need((n^8-u)%M==0 && n%3==1 && m>=6*n && m-d<6*n,"lift");
  my(f=A(m+d*x,n)/11,g=B(m+d*x,n)/23);
  need(denominator([f,g])==1 && content(f)==1 && content(g)==1,"integrality");
  need(lift(Mod(f-1,L))==0 && lift(Mod(g-4,9))==0,"weights");
  if(exact,need(lift(Mod(11*(f-1)+L,M))==0,"exact weight"));
  forprime(p=2,23,if(506%p==0||p==3,
    need(sum(j=0,p-1,subst(f*g,x,j)%p==0)==if(p<5,0,1),"fixed divisor")));
  [m,n,d]
};
node(E,T,p)={
  need(denominator(T)%p,"section denominator");
  (T[2]%p==0 && (3*T[1]^2+E.a4)%p==0)
};
witness(k,m,n,j)={
  my(s=m/n,p=A(m,n)/11,q=B(m,n)/23,S=[11,23,p,q]);
  need(s>=6 && gcd(m,n)==1 && m%6==0 && (s-4)%11==0 && (s-5)%23==0,"residues");
  if(j>=0,
    my(v=progression(k,0));
    need(v[2]==n && v[1]+j*v[3]==m && (p-1)%3^(k+1)==0 && q%9==4,"fixed progression"));
  need(#Set(S)==4 && denominator(S)==1 && isprime(p) && isprime(q),"prime support");
  my(a=4*m^2*n^2,b=(n^2-3*m^2)^2,t=a/b,u=2*s/(1-3*s^2),z=(1+3*s^2)/(1-3*s^2));
  my(D=1-18*t^2-27*t^4,c=3*t+9*t^3,E=ellinit([-(b^4+18*a^2*b^2-27*a^4),4*a*b*(b^4+27*a^4)]));
  my(P=[b^2*c,b^3*D*u],Q=[b^2*(c+D/z^2),2*b^3*D*u/z^3]);
  need(gcd(a,b)==1 && E.disc==64*(11*23*p*q)^3 && ellisoncurve(E,[P,Q])==[1,1],"model");
  need(ellap(E,3)==0 && elllocalred(E,2)[1..2]==[5,3],"base");
  need(lift(Mod(-1/(3*t),11))==7 && lift(Mod(-1/(3*t),23))==21,"Tate lines");
  my(U=elladd(E,P,Q),V=ellsub(E,P,Q));
  for(i=1,4,
    my(l=S[i]);
    need(E.c4%l && kronecker(-E.c6,l)==1 && valuation(E.disc,l)==3,"split I3");
    need(node(E,P,l) && node(E,Q,l) && node(E,U,l)==(i%2==0) && node(E,V,l)==(i%2==1),"sections"));
  my(w=apply(l->valuation(l^2-1,3)-1,S));
  need(w[3]>=k && w[4]==0,"requested weight");
  my(H=sum(i=1,4,3^w[i]));
  for(r=w[3]+1,w[3]+2,
    my(h=(3^r-2+(-1)^r)/4);
    need(h+H<2*3^(r-1),"primitive precision"));
  print([k,j,w[3],H]);
};
check()={
  my(M,v);
  [M,v]=msfromell(ellinit([-1,0]),1);
  need(denominator(mseval(M,4*v))==1 && mseval(M,4*v,[oo,3/32])==2 && mseval(M,4*v,[oo,0])==1,"old units");
  need(polisirreducible(A(x,1)) && polisirreducible(B(x,1)),"octics");
  for(k=1,60,for(e=0,1,progression(k,e)));
  print("Requested k, index (-1 for flexible), attained exponent, weight");
  witness(13,2654304,93479,-1);
  witness(14,17633004,1952743,-1);
  witness(15,28711662,3565939,-1);
  witness(20,188777054844,16975509277,2909);
  witness(22,656737781688,79737628495,1989);
  witness(24,8252689893372,1021169416765,7904);
  witness(26,142298458281414,23050673262283,4951);
  witness(28,926524431375498,145060233022075,23206);
  witness(30,1193318069123916,145060233022075,44481);
  witness(60,443220296811771183010542367326,73870049240616668865469359619,13131);
};
check();
quit
