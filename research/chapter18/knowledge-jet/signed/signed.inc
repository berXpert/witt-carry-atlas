            auto visible=[](const Row& r){
                int i=0;
                while(i<324 && (!(i%3)||!r[i])) ++i;
                return i;
            };
            int d=visible(h), s=w[0], order=109, coeff=0;
            assert(d<324);
            if(d<197){
                assert(visible(e)==d && visible(y)==d);
                Row dh{},de{},da{};
                for(int i=0;i<=108;++i){
                    dh[i]=(d+i)*h[d+i]%3;
                    da[i]=(d+i)*y[d+i]%3;
                    if(i<=36) de[i]=(d+i)*e[d+i]%3;
                }
                Row n=cube(mul(de,de,37));
                Row a5=mul(cube(da),mul(da,da,109),109);
                add(n,mul(dh,a5,109),s);
                for(int i=0;i<=108;++i) if(n[i]){
                    order=i;
                    coeff=n[i]; // de[0]^6 = 1
                    break;
                }
                // Cross-check using the first derivative of B.
                int b=visible(w);
                assert(b<324 && (b-d==72 || b-d>=108));
                int u=s*b*w[b]*y[0]*(d%3)*y[d]%3;
                if(b-d==72) assert(order==72 && coeff==u);
                else {
                    int v=(3+(b-d==108?u:0)-e[108])%3;
                    assert(order==(v?108:109) && coeff==v);
                }
            }
            unsigned char record[]={y[0],w[0],h[0],(unsigned char)std::min(d,197),
                                    h[d],(unsigned char)order,(unsigned char)coeff};
            std::cout.write((char*)record,sizeof record);
