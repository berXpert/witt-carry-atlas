default(recover,0);
T=x^8-216*x^4-3888;
F=bnfinit(T,1);
nf=F.nf;
a=Mod(x,T);u=a^2/6;
X=2*u/(u^2-3);Y=a/3;

need(ok,msg)=if(!ok,error(msg));
h=(3*X^2-1)/(2*Y);
tangent(z)=(1+z^4)*(1+h*z)+(Y-h*X)*z^3;
bid=idealstar(nf,idealpow(nf,idealprimedec(nf,3)[1],13),1,3);
clog(v)=Mod(ideallog(nf,v,bid),3);
tau(z)=subst(lift(z),x,-a);
k0=-a*(1+1/X^2)/4;
\\ Project a point-field element to a linear family on the eight labels.
project(z)={
 my(f=lift(z),s=sum(i=0,7,polcoeff(f,i)*real((1+I)^i)*k0^i),t=sum(i=0,7,polcoeff(f,i)*imag((1+I)^i)*k0^i));
 my(v=z/(s^2+t^2));v/tau(v)
};
L=apply(project,F.fu);
E=ellinit([-1,0]);
need(polisirreducible(T) && ellisoncurve(E,[X,Y]) && ellmul(E,[X,Y],3)==[0],"labels");
need(F.no==1 && bnfcertify(F),"point field");
unit=select(v->matrank(Mat([clog(v),clog(tangent(3))]))==2,L)[1];
need(idealhnf(nf,unit)==matid(8),"projected unit");
H=Mat([clog(unit),clog(tangent(3))]);

A(s)=27*s^8-18*s^4+24*s^2-1;
B(s)=243*s^8-648*s^6+54*s^4-1;
need(polisirreducible(A(x)) && polisirreducible(B(x)),"octics");

\\ Return the corrected global class, Tate-line reduction and residue size.
column(p,s)={
 my(t=lift(Mod((1-3*s^2)^2/(12*s^2),p)),S=idealprimedec(nf,p));
 my(U=select(P->P.f==1 && nfmodpr(nf,X,P)==t,S)[1]);
 my(C=select(P->nfmodpr(nf,X,P)==p-t,S)[1]);
 my(b=nfbasistoalg(nf,bnfisprincipal(F,U,3)[2]),z=project(b));
 need(C.f==if(p%3==1,1,2),"Tate degree");
 need(idealhnf(nf,b)==idealhnf(nf,U),"generator");
 need(idealval(nf,z,U)==1 && idealval(nf,z,C)==0,"valuations");
 my(d=matinverseimage(H,-clog(z)));
 need(#d==2 && H*d==-clog(z),"local adjustment");
 [z*unit^lift(d[1]),nfmodprinit(nf,C),p^C.f]
};

\\ One fixed identification of the two nontrivial cubic roots per row.
obstruct(row,w)={
 my(q=row[3],red=row[2],z=nfmodpr(nf,w,red)^((q-1)/3));
 if(z==1,0,if(cmp(z,1/z)<0,1,2))
};
obmat(P,s)={
 my(R=apply(p->column(p,s),P));
 lift(Mod(matrix(#P,#P,i,j,obstruct(R[i],R[j][1])),3))
};

\\ Discovery used a probable-prime screen. Prove all primes in the replay.
certprimes(m)={
 my(W=factor(m,30000),P=Vec(W[,1]));
 need(factorback(W)==m && #P && vecmin(apply(isprime,P)),"factorization");
 P
};
verify(K,w)={
 my(k=K[1],l=K[2],r=K[3],s0=K[4],D=6*l,s=s0+D^2*w^2/(1+D*w^2));
 need(isprime(l) && (l-1)%3^(k+1)==0 && A(r)%l==0,"mark");
 need(s0%6==0 && s0%121==4 && s0%529==5 && s0%l==r && s>=6,"surface");
 my(n=denominator(s),m=numerator(s),a1=n^8*A(s),b1=n^8*B(s));
 need(m%6==0 && gcd(n,D)==1 && gcd(a1,b1)==1 && valuation(a1,l)==1,"fibre");
 my(W=concat([l],certprimes(a1/l)),Z=certprimes(b1),R=concat(W,Z));
 my(P=concat(vector(#W-1,i,W[i]),vector(#Z-1,i,Z[i])));
 my(M=obmat(P,s),d=matrank(Mod(M,3)));
 need(#Set(R)==#R && d==#R-2,"rank");
 need(M==matrix(#P,#P,i,j,if(i==j,0,M[i,j])) && apply(sign,M)==apply(sign,M~),"reciprocity");
 print([k,l,r,s0,w,P,d,sum(i=1,#R,3^(valuation(R[i]^2-1,3)-1))])
};

{K=[[1,397,99,26522478],
   [2,1297,109,370250808],
   [3,1297,109,370250808],
   [4,12637,3380,4219624050],
   [5,64153,6613,1746700344],
   [6,139969,21908,42904999416],
   [7, 603613, 94464, 205110206316],
   [8, 629857, 29285, 92374227048],
   [9, 4723921, 503701, 1234441367658],
   [10, 8503057, 2542796, 491853371904],
   [11, 8503057, 2542796, 491853371904],
   [12, 133923133, 15772203, 22232729004666]];}
W0=[639,554,554,834,182,36,804,562,965,128,128,2558];
forprime(p=5,31,if(p!=11 && p!=23,need(!#polrootsmod(A(x)*B(x),p),"small prime")));
s1=lift(chinese(Mod(4,11),Mod(5,23)));
need(A(s1)%11==0 && B(s1)%23==0 && matrank(Mod(obmat([11,23],s1),3))==2,"fixed pair");
print("The pair at 11 and 23 has rank 2.");
print("[k, ell, root, s0, w, minor primes, minor rank, full weight]");
for(i=1,#K,verify(K[i],W0[i]))
