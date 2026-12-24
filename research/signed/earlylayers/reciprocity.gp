default(recover,0);
require(ok,msg)=if(!ok,error(msg));
poly=x^8-216*d^2*x^4-3888*d^4;
D=nfinit(poly);
a=Mod(x,poly); u=a^2/(6*d); xt=2*d*u/(u^2-3); yt=d*a/3;
P=if(d==91,[20024,2536932],[221812950844/1771561,94490432812124196/2357947691]);
s=3/23;det=1-18*s^2-27*s^4;xh=23^2*(det*xt/(1+3*s*xt/d)+d*(3*s+9*s^3));yh=23^3*det*yt/(1+3*s*xt/d);
H=ellinit([-d^2*(23^4+18*3^2*23^2-27*3^4),4*d^3*3*23*(23^4+27*3^4)]);
require(ellisoncurve(H,[xh,yh]) && ellisoncurve(H,P) && ellmul(H,[xh,yh],3)==[0],"flex or point");
f=P[2]-yh-(P[1]-xh)*(3*xh^2+H.a4)/(2*yh);
rr=nfgaloisapply(D,-a,f)/f;
r=subst(read(Str("rational-hesse-",d,".txt")),x,a);
vh=varhigher("v",x);
require(nfgaloisapply(D,-a,r)*r==1 && #nfroots(D,vh^3-r/rr)==1,"rational class");

p=1297; W=polrootsmod(poly,p);
c=select(w->my(z=w^2/(6*d));2*d*z/(z^2-3)==-d*23/9,W)[1];
ii=sqrt(Mod(-1,p)); e=-c*(1+81/23^2)/4;
A=[c,c*ii,e*(1+ii),e*(1-ii)];
Ar=concat(A,-A);
Eps=concat([1,1,-1,-1],[1,1,-1,-1]);
bp=vector(8,i,ii*Ar[i]*Eps[i]);
g=znprimroot(p);
z27=select(z->z^9-z^(-9)==ii*(c^4/d^2-108)/72,apply(i->g^(48*i),[1..26]))[1];
rho=vector(3,i,z27^((-2)^(i-1))); ts=apply(z->z^3+z^-3,rho);
require(Set(Ar)==Set(Vec(W)) && Set(bp)==Set(Ar) && #Set(ts)==3,"labels");
for(j=1,8,require(z27^9-z27^(-9)==ii*Eps[j]*(Ar[j]^4/d^2-108)/72,"orientation"));
P8=apply(a0->idealadd(D,p,a-lift(a0)),Ar);
vl=apply(v->idealval(D,r,idealfactor(D,v)[1,1]),P8);
I8=matid(8);
for(j=1,8,I8=idealmul(D,I8,idealpow(D,P8[j],vl[j])));
require(I8==idealhnf(D,r),"r support");
print(d," rational flex class, valuations ",vl);
reslog(K,v,bid)=Mod(ideallog(K,v,bid)[1],27)/ideallog(K,lift(g),bid)[1];
ru=vector(8,j,reslog(D,r/p^vl[j],idealstar(D,P8[j],1,27)));
[F,b,t,q]=polcompositum(poly,x^3-3*x+1,3);
B=nfinit(F);
PP=matrix(3,8,i,j,idealadd(B,idealadd(B,p,b-lift(bp[j])),t-lift(ts[i])));
bids=apply(v->idealstar(B,v,1,27),PP);
cl=apply(v->znlog(g^48,v,27),rho);
tame(z,V)={
 my(U=matrix(3,8,i,j,reslog(B,z/p^V[i,j],bids[i,j])));
 sum(i=1,3,cl[i]*sum(j=1,8,V[i,j]*ru[j]-vl[j]*U[i,j]))
};
valmat=matrix(3,8);
valmat[1,]=if(d==91,[0,-1,1,0,0,0,0,0],[3,-1,1,-3,0,0,0,0]);
Id=matid(24);
for(j=1,8,Id=idealmul(B,Id,idealpow(B,PP[1,j],valmat[1,j])));
coord=Mat(vector(24,i,nfalgtobasis(B,b^((i-1)%8)*t^((i-1)\8))));
readelt(z)=nfbasistoalg(B,coord*Col(z[2])/z[1]);
GU=apply(readelt,readvec(Str("relations",d,".txt")));
for(i=1,4,require(idealhnf(B,GU[i])==if(i==4,Id,matid(24)),"principal ideal"));
TG=vector(4,i,tame(GU[i],if(i==4,valmat,matrix(3,8))))~;
print("three units and one principal ideal, tame logs ",lift(TG~));

sneg(v)=nfgaloisapply(B,t-q*b,v);
ks=select(u->u%3 && u%2,[1..108]);
Tr=vector(17);Tr[1]=3;Tr[2]=3;Tr[3]=9;
for(j=4,17,Tr[j]=3*Tr[j-1]+(t-2)*Tr[j-3]);
nl(k)={
 my(i=5*k%8,j=8*k%9,u=b^i*3^((k-45*i-8*j)/72));
 1+u*Tr[j+1]+u^2*(Tr[j+1]^2-Tr[2*j+1])/2+u^3*(t-2)^j
};
J=idealstar(B,idealpow(B,idealprimedec(B,3)[1],85),1,27);
require(J.cyc==vector(24,i,27),"local exponent");
lg(v)=Mod(ideallog(B,v/sneg(v),J),27)/2;
N=2*Mat(apply(k->lg(nl(k)),ks))~;
GL=Mat(apply(lg,GU))~;
[rows,cols]=matindexrank(Mod(lift(N),3));
rows=Vec(rows);cols=Vec(cols);
require(#rows==12,"odd norm rank");
NI=Mod(lift(vecextract(N,rows,cols))^-1,27);
H0=vecextract(N,rows,[1..24]);
expansion(M)={
 my(U=vecextract(M,[1..matsize(M)[1]],cols)*NI);
 require(U*H0==M,"norm preimages");
 U
};
W=readvec("../oddsign/probes.txt")[if(d==91,1,2)];
R=Mod(W[,1],27); S=Mod(W[,2..10],27);
NR=expansion(N); GR=expansion(GL);
R0=vecextract(R,rows); S0=vecextract(S,rows,[1..9]);
rhs=lift(R-NR*R0); lhs=lift(S-NR*S0);
grhs=lift(GR*R0+TG); glhs=lift(GR*S0);
require(rhs%9==0*rhs && grhs%9==0*grhs,"congruence mod nine");
X=Mod(matconcat([lhs;glhs[1..3,]]),3);
Y=Mod(concat(rhs,grhs[1..3])/9,3);
ans=matinverseimage(X,Y);
require(matrank(X)==9 && X*ans==Y,"signed solution");
print("norm, signed local, with units ranks ",[#rows,matrank(Mod(lhs,3)),matrank(X)]);
\\ Columns of S decrease in length. Applying T^3 moves each down three places.
require(Mod(lift(S[,4..9]),3)*ans[1..6]==Mod(lift(R),3),"rational restriction");
print("signed coordinates ",lift(ans~));
ob=lift(Mod(grhs[4]/9,3)-glhs[4,]*ans);
require(ob!=0,"third-order coefficient");
print("Frobenius obstruction ",ob);
quit
