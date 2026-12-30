            // All three stripped origins are multiples of three.
            auto head=[](const Row&r){
                int i=0;
                while(i<324 && (!(i%3)||!r[i])) ++i;
                return i;
            };
            int H=head(h), E=head(e), A0=head(y);
            auto trit=[](const Row&r,int i){return i<324 ? int(r[i]):0;};
            std::cout << int(y[0]) << ' ' << int(w[0]) << ' ' << int(h[0])
                      << ' ' << H << ' ' << trit(h,H)
                      << ' ' << E << ' ' << trit(e,E)
                      << ' ' << A0 << ' ' << trit(y,A0);
            if(std::max(H,std::max(E,A0))==324){
                std::cout << " -1 0 0\n";
                continue;
            }
            auto derivative=[](const Row&r,int i){
                Row d{};
                for(int j=i;j<324;++j)d[j-i]=j%3*r[j]%3;
                return d;
            };
            Row dh=derivative(h,H), de=derivative(e,E), da=derivative(y,A0);
            int left=2267+H+5*(323+A0), right=6*(647+E);
            int base=std::min(left,right);
            int len=std::min(left-base+324-std::max(H,A0),right-base+3*(324-E));
            assert(len>0 && len<=324);
            Row n{};
            Row da5=mul(cube(da),mul(da,da,len),len);
            add(n,mul(dh,da5,len),1,left-base);
            add(n,cube(mul(de,de,(len+2)/3)),1,right-base);
            int i=0;
            while(i<len && !n[i])++i;
            std::cout << ' ' << i << ' ' << (i<len?int(n[i]):0) << ' ' << len << '\n';
