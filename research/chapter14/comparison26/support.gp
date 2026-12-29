read("research/signed/retention/retention.gp");
support26(row,id)={
 if(#row!=14 || row[8]!=4,return());
 my(v=row[4],l=2+#v,P=concat([11,23],v),s=row[2]/row[3]);
 forstep(i=11,13,2,
   for(j=1,#row[i],
     my(p=row[i][j]);
     if(!setsearch(v,p),P=concat(P,[p]))));
 need(#P==l+6 && #Set(P)==#P,"support size");
 my(N=Mod(obmat(P,s),3),B=N[1..l,l+1..l+6],Y0=-N[1..l,1..l]^-1*B);
 my(S=N[l+1..l+6,l+1..l+6]+N[l+1..l+6,1..l]*Y0);
 need(matrank(S)==4-row[9],"rank");
 for(mask=0,63,
   my(Z=matdiagonal(vector(6,i,1+bittest(mask,i-1)))*S);
   if(Z==-Z~,
     print([id,row[1],row[2],row[3],mask,lift(vector(6,i,Vec(Z[i,])))]);
     return()));
 error("skew scaling")
};
{for(id=23,25,
  my(rows=readvec(Str("research/chapter14/family",id,"/panel.txt")));
  for(i=1,#rows,support26(rows[i],id)))}
quit
