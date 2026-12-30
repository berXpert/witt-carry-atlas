            // Only inspect H through offset 196 to select the rule.
            int k=0,s=w[0];
            while(k<197 && (!(k%3)||!h[k])) ++k;
            int head=0, order=109, term=0;
            if(k<197){
                head=h[k];
                // This longer diagnostic prefix tests the reduction to S.
                // The decoder clips again in census.py.
                for(int i=0;i<k;i++) assert(!(i%3) || (!e[i] && !y[i]));
                assert(e[k] && y[k]);
                Row dh{},de{},da{};
                for(int i=0;i<=108;i++){
                    dh[i]=(k+i)*h[k+i]%3;
                    da[i]=(k+i)*y[k+i]%3;
                    if(i<=36) de[i]=(k+i)*e[k+i]%3;
                }
                Row denominator=cube(mul(de,de,37));
                Row a6=cube(mul(da,da,37));
                Row f=denominator;
                Row a5=mul(cube(da),mul(da,da,109),109);
                add(f,mul(dh,a5,109),s);
                for(int i=0;i<=108;i++){
                    assert(denominator[i]==a6[i]);
                    int v=(dh[i]+s*da[i])%3;
                    if(order==109){
                        assert(f[i]==s*v*da[0]%3);
                        if(v){
                            order=i;
                            term=f[i];
                        }
                    }
                }
                assert(order==72 || order==108 || order==109);
            }
            unsigned char record[]={y[0],w[0],h[0],(unsigned char)k,
                                    (unsigned char)head,(unsigned char)order,
                                    (unsigned char)term};
            std::cout.write((char*)record,sizeof record);
