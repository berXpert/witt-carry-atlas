read("research/chapter14/rank5/signs.gp");
h=section(6)[1];K=bnfinit(x^3+h.a4*x+h.a6,1);
print("start ",K.cyc);
print(bnfcertify(K));print(gettime());
