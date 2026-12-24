default(recover,0);
require(ok,msg)=if(!ok,error(msg));
poly=x^8-216*d^2*x^4-3888*d^4;
[F,a,t,q]=polcompositum(poly,x^3-3*x+1,3);
C=nfinit(F);
u=a^2/(6*d);
xt=2*d*u/(u^2-3); yt=d*a/3;
E=ellinit([-d^2,0]);
require(ellisoncurve(E,[xt,yt]) && ellmul(E,[xt,yt],3)==[0],"torsion");
k=-a*(1+d^2/xt^2)/4;
coord=Mat(vector(24,i,nfalgtobasis(C,a^((i-1)%8)*t^((i-1)\8))));
inv=coord^-1;
repr(z)=inv*nfalgtobasis(C,z);
element(z)=nfbasistoalg(C,coord*z);
tau(v)=nfgaloisapply(C,t-q*a,v);

places(p)={
 my(W=polrootsmod(poly,p),J=polrootsmod(x^3-3*x+1,p),L=List(),c,r,e,b,A,D,H);
 c=select(w->my(z=w^2/(6*d));2*d*z/(z^2-3)==-d*23/9,W)[1];
 r=sqrt(Mod(-1,p)); e=-c*(1+81/23^2)/4;
 A=[c,c*r,e*(1+r),e*(1-r)];
 require(#Set(concat(A,-A))==8 && #J==3 && #W==8,"root counts");
 require(Set(concat(A,-A))==Set(Vec(W)),"root identities");
 b=J[1];
 for(i=1,3,
  my(v=vector(4,j,idealadd(C,idealadd(C,p,a-lift(A[j])),t-lift(b))));
  require(vecmin(apply(P->idealnorm(C,P)==p,v)),"split primes");
  listput(L,v); b=b^2-2
 );
 Vec(L)
};
places37=places(37);
places1297=places(1297);

ide(W0)={
 my(h0=idealmul(C,W0[2],idealdiv(C,W0[3],W0[4])));
 idealdiv(C,h0,nfgaloisapply(C,t-q*a,h0))
};

readelt(z)=element(Col(z[2])/z[1]);
W=apply(readelt,readvec(Str("witness",d,".txt")));
for(i=1,2,H=idealdiv(C,W[i],ide([places37,places1297][i][1]));require(idealfactor(C,H)[,2]%3==0*idealfactor(C,H)[,2],"residual ideal"));
for(i=3,5,require(idealhnf(C,W[i])==matid(24),"units"));
print(d," two tame ideal tests and three units");
ma=Mat(vector(24,i,nfalgtobasis(C,k^((i-1)%8)*t^((i-1)\8)*real((1+I)^((i-1)%8)))));
mb=Mat(vector(24,i,nfalgtobasis(C,k^((i-1)%8)*t^((i-1)\8)*imag((1+I)^((i-1)%8)))));
project(z)={
 my(w=repr(z),v=z/(nfbasistoalg(C,ma*w)^2+nfbasistoalg(C,mb*w)^2));
 v/tau(v)
};
J=idealprimedec(C,3)[1];
bid=idealstar(C,idealpow(C,J,37),1,3);
clog(v)=Mod(ideallog(C,v,bid),3);
h=(3*xt^2-d^2)/(2*yt);
tangent(z)=(1+d^2*z^4)*(1+h*z)+(yt-h*xt)*z^3;
odd=Mat(vector(3,j,clog(tangent((1+t)^j))));
ks=select(i->i%3,[1..36]);
unit(l)={my(i=7*l%8,j=2*l%3);1+a^i*(1+t)^j*3^((l-15*i-8*j)/24)};
v3=[0,0,0,0,0,0,0,2,0,0,0,0,1,0,1,2,0,0,0,0,1,0,2,0];
even=Mat([clog(unit(35)),clog(unit(19)*unit(31)*unit(35)),sum(i=1,24,v3[i]*clog(unit(ks[i])))]);
print("signs ",[matrank(odd),matrank(even),matrank(concat(odd,even))]);
V=apply(project,W);
logs=Mat(apply(clog,V));
atp(pl)={
 my(P=pl[1],bID=idealstar(C,P,1,3),p=idealnorm(C,P),g=lift(znprimroot(p)));
 [bID,Mod(ideallog(C,g,bID)[1],3)]
};
pl=apply(atp,concat(places37,places1297));
obs(z)=vector(6,j,ideallog(C,z,pl[j][1])[1]/pl[j][2])~;

X=logs[,3..5];
U=Mat(apply(obs,V));
pairings(sign,rk,ord)={
 my(W0=concat(X,sign),Y=matinverseimage(W0,-logs[,1..2]),Z=U[,1..2]+U[,3..5]*Y[1..3,]);
 require(matrank(W0)==6 && W0*Y==-logs[,1..2],"local adjustment");
 print("adjust ",lift(Y));
 print("obstructions ",lift(Z));
 my(A=matrix(6,6,i,j,Z[1+3*((i-1)\3)+(i-j)%3,1+(j-1)\3]));
 my(f=sum(i=1,3,lift(Z[3+i,2])*Mod(1,3)*(1+x)^(i-1)));
 require(matrank(A)==rk && min(3,valuation(f,x))==ord,"rank or order");
 print("rank ",matrank(A)," self order capped at three ",min(3,valuation(f,x)));
};
print("odd");
pairings(odd,if(d==91,4,2),3);
print("even");
pairings(even,4,1);
