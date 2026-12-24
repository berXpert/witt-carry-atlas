\\ Optional discovery replay. No exhaustiveness claim.
default(recover,0);
f = y^3-3*y+1;
nf = nfinit(f);
maps(p) = {
  my(r=polrootsmod(f,p), V,w=[1/2,0,1/3,1]);
  if(!#r,return(vector(4,k,lift(Mod(w[k],p))*matid(3))));
  V=matrix(3,3,i,j,r[i]^(j-1));
  vector(64,k,lift(V^-1*matdiagonal(vector(3,j,w[1+((k-1)\4^(j-1))%4]))*V))
};

norm3(v) = {
  my(a=v[1],b=v[2],c=v[3]);
  a^3+6*c*a^2+(-3*b^2+3*c*b+9*c^2)*a-b^3+3*c^2*b+c^3
};
hits = Map();
testpair(v) = {
  my(a=v[1..3], b=v[4..6], u=norm3(a)*norm3(b)*norm3(a+b)*norm3(a-b), X, Y);
  if(!u || !issquare(tw*u),return());
  X=tw*Mod(Polrev(Vec(a),y),f)/Mod(Polrev(Vec(b),y),f);
  if(poldegree(lift(X))<=0 || mapisdefined(hits,lift(X)),return());
  Y=nfroots(nf,x^2-(X^3-tw^2*X));
  if(#Y,mapput(hits,lift(X),lift(Y[1])))
};
scan(bound) = {
  my(M,H,Z,I3=matid(3));
  for(i=1,#m,for(j=1,#n,
    M=(lift(chinese(Mod(1,p),Mod(0,q)))*m[i]+lift(chinese(Mod(1,q),Mod(0,p)))*n[j])%(p*q);
    H=matconcat([-2*p*q*I3,I3-2*M;p*q*I3,M]);
    H=H*qflll(H);
    Z=H*qfminim(H~*H,bound)[3];
    for(k=1,#Z,testpair(Z[,k]))
  ))
};
{for(ii=1,4,
tw=[299,731,1073,1178][ii];p=[13,17,29,19][ii];q=[23,43,37,31][ii];
m=maps(p);n=maps(q);hits=Map();print(tw);
scan(3000);
print("distinct nonrational x found = ",#hits);
for(i=1,min(3,#hits),my(X=Vec(hits)[i]);print([X,mapget(hits,X)]))
)};quit(0)
