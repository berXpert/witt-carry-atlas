default(recover,0);
require(ok,msg)=if(!ok,error(msg));
coords(v)={
 my(c=liftall(v));
 vector(72,k,polcoef(polcoef(c,(k-1)\8,x), (k-1)%8,y))~
};
prepare(d0)={
 d=d0;
 a=Mod(y,y^8-216*d^2*y^4-3888*d^4);
 w=Mod(x-1,subst(x^3-3*x+1,x,(x-1)^3-3*(x-1)));
 t=w^3-3*w;
 pi0=a^5*(1+w)^8/81;
 trmat=Mat(vector(72,k,coords(pi0^(k-1))))^-1;
 eis=x^72-Polrev(trmat*coords(pi0^72));
 require(valuation(eis-x^72,3)==1 && valuation(polcoef(eis,0),3)==1,"uniformizer");
 my(s=(a^4/d^2-108)/72,p=1,q=w);
 for(j=3,9,my(b=w*q-p);p=q;q=b);
 z27=(w+I*s/q)/2;
 require(z27^9==(-1+I*s)/2,"root of unity");
}
series(v)={
 my(u=Polrev(trmat*coords(v)),c=polcoef(u,0));
 if(Mod(real(c),3)==-1,u=-u;c=-c);
 u+=(1-c)/polcoef(eis,0)*eis;
 require(valuation(real(u),3)>=0 && valuation(imag(u),3)>=0,"integral lift");
 u
};
denom()={
 my(Z=(series(z27)*Mod(1,27))^27-1,lo=Z%x^108,hi=(Z-lo)\x^108);
 require(liftall(lo)*Mod(1,3)==0 && liftall(polcoef(hi,0))*Mod(1,3)!=0,"root depth");
 my(iv=1/(hi+O(x^325)));
 den=truncate(iv*(x^216-x^108*lo*iv+(lo*iv)^2))
};
logs(u)={
 my(v=u*Mod(1,3^8),g=truncate(x*deriv(v,x)/(v+O(x^325))),h=subst(conj(g),x,x^3)%x^325);
 my(l=Polrev(vector(325,j,if(j==1,0,liftall(polcoef(g-h,j-1))/(j-1)))));
 [liftall(g),liftall(h),l]*Mod(1,27)
};
rowvec(v)=Vec(v%x^325,-325);
pairrow(A)=concat(rowvec(den*A[1]),-rowvec(den*A[3]));
paircol(B)=concat(Vecrev(B[3],325),Vecrev(B[2],325))~;
probe(k)={my(i=5*k%8,j=8*k%9);1+(I*a)^i*(1+w)^j*3^((k-45*i-8*j)/72)};

ks=select(k->k%3,[1..108]);
js=select(k->k%2,ks);
unit(k)={my(i=5*k%8,j=8*k%9);1+a^i*(1+w)^j*3^((k-45*i-8*j)/72)};
response(u)={
 my(L=logs(series(u)));
 (2*real(liftall(P*paircol(L))))%27
};
localtests(d0)={
 prepare(d0);denom();
 P=Mat(apply(k->pairrow(logs(series(probe(k))))~,js))~;
 my(Z=response(z27),v);
 for(j=1,36,
   v=norm(norm(norm(probe(js[j]))));
   require(valuation(v-1,3)>=3 && Mod(Z[j]+(v-1)/27,27)==0,"norm sign")
 );
 my(B=Mat(apply(k->response(unit(k)),ks))*Mod(1,3));
 require(matrank(vecextract(B,"..",select(k->ks[k]%2,[1..72])))==36,"cube dual");
 my(vs=readvec("vectors.txt"),off=if(d==91,0,9));
 my(A=B*Mat(vector(9,j,vs[off+j]~)));
 require(matrank(A)==9,"signed block");
 my(R=response(subst(read(Str("../earlylayers/rational-hesse-",d,".txt")),x,a)+0*w));
 print(concat(R,lift(A)))
};
localtests(91);
localtests(97);
quit
