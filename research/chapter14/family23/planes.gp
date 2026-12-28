read("research/signed/retention/retention.gp");
\\ Post-score diagnostic on every order-four input, in the original column bases.
dirs23=select(v->v!=0 && v[vecmin(select(i->v[i]!=0,[1..4]))]==1,vector(81,i,vector(4,j,floor((i-1)/3^(4-j))%3)~));
need(#dirs23==40,"projective directions");
dirs23=Mod(Mat(dirs23),3);
skew23(T0)={
 for(i=0,15,
   my(D=matdiagonal(vector(4,j,1+bittest(i,j-1))),Z0=D*T0);
   if(Z0==-Z0~,return(Z0)));
 error("row scaling")
};
test23(row)={
 if(#row!=14 || row[8]!=4,return());
 my(v=row[4],l=2+#v,pr=concat([11,23],v),s=row[2]/row[3]);
 forstep(i=11,13,2,
   my(W=select(p->!setsearch(v,p),row[i]));
   need(vecmax(row[i+1])==1,"simple tail");
   if(#W>1,pr=concat(pr,W[2..#W])));
 need(#pr==l+4,"order");
 my(N=Mod(obmat(pr,s),3),B=N[1..l,l+1..l+4],Y0=-N[1..l,1..l]^-1*B);
 my(Z0=skew23(N[l+1..l+4,l+1..l+4]+N[l+1..l+4,1..l]*Y0));
 my(C0=N*matconcat([Y0;matid(4)])*dirs23,Q0=dirs23~*Z0*dirs23);
 my(lines=select(i->C0[,i]==0,[1..40]),I0=sum(i=1,40,sum(j=i+1,40,Q0[i,j]==0))/6);
 need(lines==select(i->Q0[,i]==0,[1..40]) && #lines==row[10],"line tests");
 need(denominator(I0)==1 && 27*#lines==40+4*(3*I0-130),"plane identity");
 print([row[1],row[2],row[3],I0,Vec(lines)])
};
rows23=readvec("research/chapter14/family23/panel.txt");for(i=1,#rows23,test23(rows23[i]));
quit
