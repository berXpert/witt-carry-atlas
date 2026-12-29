            if(B[0]==3-p && q==p && rec[108]==3-p && k%2==p-1){
                int i=0,j=0;
                while(i<324 && (!(i%3)||!y[i]))i++;
                while(j<324 && (!(j%3)||!w[j]))j++;
                assert(i<=216 && j>i && (3+w[108]-p*y2[108]%3)%3==p);
                std::cout<<i<<' '<<j<<"\n";
            }
