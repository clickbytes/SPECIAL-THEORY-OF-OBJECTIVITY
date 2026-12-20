        // Restricted to the four interior vertices. Terminals stay in positions 0 and 1.
        auto swap_symmetric=[&](int i,int j,int k) {
            if(i==j) return;
            for(int t=0;t<=k;++t) std::swap(block[i][t],block[j][t]);
            for(int t=0;t<=k;++t) std::swap(block[t][i],block[t][j]);
        };
        auto safe=[&](long double ratio) {
            minimum=std::min(minimum,ratio);
            if(!std::isfinite(ratio) || ratio<=std::max(1.0e-12L,128*std::numeric_limits<long double>::epsilon())) {
                *minimum_scaled_pivot=static_cast<double>(minimum);
                return false;
            }
            return true;
        };
        int k=5;
        while(k>=2) {
            long double scale=0,diag=0,off=0;
            int p=k,a=k,b=k-1;
            for(int i=0;i<=k;++i) for(int j=0;j<=i;++j) {
                const long double value=std::abs(block[i][j]);
                if(!std::isfinite(value)) return -3;
                scale=std::max(scale,value);
                if(j>=2 && i==j && value>diag) {diag=value; p=i;}
                if(j>=2 && i!=j && value>off) {off=value; a=i; b=j;}
            }
            if(scale==0) { *minimum_scaled_pivot=0.; return -1; }
            if(diag>=0.5L*off) {
                if(!safe(diag/scale)) return -1;
                swap_symmetric(p,k,k);
                const long double d=block[k][k];
                negative+=d<0;
                for(int i=0;i<k;++i) for(int j=i;j<k;++j) {
                    block[i][j]-=block[i][k]*(block[j][k]/d);
                    block[j][i]=block[i][j];
                }
                --k;
            } else {
                // a>b, hence b cannot move when a swaps with k.
                swap_symmetric(a,k,k);
                swap_symmetric(b,k-1,k);
                const long double u=block[k][k]/off, w=block[k-1][k-1]/off;
                const long double v=block[k][k-1]/off;
                const long double det=u*w-v*v;
                if(!(det<0)) return -3;
                // The smaller absolute eigenvalue is at least off-diag.
                if(!safe((off-diag)/scale)) return -1;
                ++negative;
                for(int i=0;i<k-1;++i) {
                    const long double x=block[i][k]/off, y=block[i][k-1]/off;
                    const long double left=(w*x-v*y)/det, right=(u*y-v*x)/det;
                    for(int j=i;j<k-1;++j) {
                        block[i][j]-=left*block[j][k]+right*block[j][k-1];
                        block[j][i]=block[i][j];
                    }
                }
                k-=2;
            }
        }
