#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <limits>
#include <vector>

// The terminal matrices include all child edge contributions to D-A-lambda*D.
struct Terminal {
    long double left, cross, right;
};

extern "C" int reduce_inertia(
    const int32_t* slots, const uint8_t* births, int events, int cutoff,
    double lambda, double* output, double* minimum_scaled_pivot
) {
    constexpr int T[6][2]={{0,2},{2,1},{2,3},{3,4},{4,5},{5,3}};
    constexpr int D[6][2]={{0,2},{2,3},{3,5},{2,4},{4,5},{5,1}};
    const long double diagonal=1.0L-static_cast<long double>(lambda);
    std::vector<Terminal> edges(1+5*events,{diagonal,-1,diagonal});
    long double minimum=1;
    int negative=0;
    for (int t=events-1;t>=cutoff;--t) {
        const int parent=slots[t], tail=5*t;
        if(parent<0||parent>tail) return -2;
        long double block[6][6]={};
        const auto& motif=births[t]?D:T;
        for(int k=0;k<6;++k) {
            const int a=motif[k][0],b=motif[k][1];
            const auto& edge=edges[tail+k];
            block[a][a]+=edge.left;
            block[a][b]+=edge.cross;
            block[b][a]+=edge.cross;
            block[b][b]+=edge.right;
        }
        // Eliminate internal vertices, retaining terminal indices 0 and 1.
        for(int k=5;k>=2;--k) {
            long double scale=0;
            for(int i=0;i<=k;++i)
                for(int j=0;j<=k;++j)
                    scale=std::max(scale,std::abs(block[i][j]));
            const long double pivot=block[k][k];
            if (scale<=0||!std::isfinite(scale)||!std::isfinite(pivot))
                return -3;
            const long double scaled=std::abs(pivot)/scale;
            minimum=std::min(minimum,scaled);
            if(scaled<128*std::numeric_limits<long double>::epsilon()) {
                *minimum_scaled_pivot=static_cast<double>(minimum);
                return -1;
            }
            if(pivot<0) ++negative;
            for(int i=0;i<k;++i)
                for(int j=i;j<k;++j) {
                    block[i][j]-=block[i][k]*block[j][k]/pivot;
                    block[j][i]=block[i][j];
                }
        }
        const Terminal reduced{block[0][0],block[0][1],block[1][1]};
        edges[tail]=edges[parent];
        edges[parent]=reduced;
    }
    for(int k=0;k<1+5*cutoff;++k) {
        output[3*k]=static_cast<double>(edges[k].left);
        output[3*k+1]=static_cast<double>(edges[k].cross);
        output[3*k+2]=static_cast<double>(edges[k].right);
    }
    *minimum_scaled_pivot=static_cast<double>(minimum);
    return negative;
}
