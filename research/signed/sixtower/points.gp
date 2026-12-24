\\ Explicit cubic points from two binary quadratic forms and a square test.
default(recover,0);
f=y^3-3*y+1; K=nfinit(f); t=Mod(y,f);
need(c,msg)=if(!c,error(msg));
sig(a)=subst(lift(a),y,t^2-2);
mkpoint(d,X,Y)={
 my(z=d*X/Y,R=nfroots(K,x^2-z^3+d^2*z));
 need(#R==2 && poldegree(lift(z))==2,"cubic point");
 [z,R[1]]
};
conic(d,A,B,C,D,u,w,z,r,s)={
 my(L=2*A*r^2-C*s^2,M=4*A*u*r-2*C*w*s,U=u*L-r*M,W=w*L-s*M,X=A*U^2,Y=X-C*W^2);
 need(2*A*u^2==C*w^2+D*z^2 && X+Y==D*(z*L)^2,"conic");
 need(#nfroots(K,x^2-Y/B)==2,"denominator square");
 mkpoint(d,X,Y)
};
first(d)={
 my(A=-5*t^2+3*t+3,u=3*t^2-2*t-4,w=3*t^2-3*t+2,v=17-17*t);
 my(r=-597+353*t-124*t^2,s=289-259*t-261*t^2);
 my(L=2*r^2-s^2,M=4*u*r-2*w*s,U=u*L-r*M,W=w*L-s*M);
 need(A*(2*U^2-W^2)==(v*L)^2,"first conic");
 mkpoint(d,U^2,U^2-W^2)
};
audit(d,P,Q,p)={
 my(E=ellinit([-d^2,0]),r=polrootsmod(f,p),T,M,S=[]);
 need(isprime(p) && p>3 && d%p && #r==3,"prime");
 for(i=1,2,
   T=if(i==1,P,Q);need(ellisoncurve(E,T),"point");
   T=ellsub(E,apply(sig,T),T);
   need(elladd(E,T,elladd(E,apply(sig,T),apply(sig,apply(sig,T))))==[0],"trace");
   S=concat(S,[T,apply(sig,T)])
 );
 M=matrix(6,4,i,j,kronecker(lift(subst(lift(S[j][1]),y,r[(i+1)\2])+((i-1)%2)*d),p));
 if(!prod(i=1,6,prod(j=1,4,M[i,j])),return(0));
 M=(matrix(6,4,i,j,1)-M)/2;
 if(matrank(Mod(M,2))<4,return(0));
 print(d," prime ",p," roots ",lift(r)," binary rows ",M);
 1
};
d=119323;
P=first(d);
Q=conic(d,-15*t^2-9*t+20,t^2+1,-15*t^2+5*t+19,-9*t^2-83*t+189,-30*t^2-9*t+56,37*t^2+26*t-51,5*t^2-2*t-17,-5*t^2+3*t+7,t^2-5*t-2);
need(audit(d,P,Q,127),"orbit independence");
E=ellinit([-d^2,0]);
A=[-240781713216991753870859/3364290649497755747025,196983270765986177918918100594049576064/195137287052485229181873179753625];
B=[551440506655806862615389321691505249164896025/4619148011520089441281496048137057764496,-405106093509556956957603541700218576837709649963287826522786757245/313937227023822571236856198346422310912860639934028171300544];
need(ellisoncurve(E,A) && ellisoncurve(E,B),"rational points");
need(ellcard(E,7)%3 && ellrank(E,0,[A,B])[2]==2,"rational bounds");
projection(p,U,V)={
 my(H=ellinit(E,p),n=ellcard(H),S=ellmul(H,U,n/3),R=ellmul(H,V,n/3));
 need(n%3==0 && n%9 && S==[0] && R!=[0],"projection");
 print(d," projection ",p," ",n," ",lift(S)," ",lift(R))
};
projection(11,A,B);
projection(23,B,A);
d=273547;
P=conic(d,t^2+3*t-2,16091,t^2+7*t-5,1,-3*t^2-t+7,-3*t^2-t+7,-t^2-t+6,-25*t^2+82*t+166,214*t^2+100*t-340);
print(d," nonrational x ",lift(P[1]));
quit
