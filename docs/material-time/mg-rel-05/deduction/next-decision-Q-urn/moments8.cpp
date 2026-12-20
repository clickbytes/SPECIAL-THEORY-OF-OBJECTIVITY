#include <array>
#include <cstdint>
#include <iomanip>
#include <iostream>

int choose(int n,int k) {
    int value=1;
    for(int i=1;i<=k;++i) value=value*(n-i+1)/i;
    return value;
}

int main() {
    using R=long double;
    const R f=1.L/8;
    std::array<R,9> moment{},km{};
    moment.fill(1);
    km[0]=1;
    R positive=1,negative=1;
    for(int k=1;k<=8;++k) {
        positive*=5;
        negative*=-7;
        km[k]=(1-f)*positive+f*negative;
    }
    std::cout << std::setprecision(20) << "g";
    for(int k=1;k<=8;++k)std::cout << ",m" << k;
    std::cout << '\n';
    for(std::int64_t M=1;M<279936;M+=5) {
        std::array<R,9> aa{},bb{};
        aa[0]=bb[0]=1;
        R a=R(M)/(M+5),b=1/R(M+5);
        for(int k=1;k<=8;++k){aa[k]=aa[k-1]*a;bb[k]=bb[k-1]*b;}
        auto previous=moment;
        for(int k=1;k<=8;++k) {
            R value=0;
            for(int j=0;j<=k;++j)
                value+=choose(k,j)*aa[k-j]*bb[j]*km[j]*previous[k-j+(j%2)];
            moment[k]=value;
        }
        int g=(M+5==216?3:M+5==7776?5:M+5==279936?7:0);
        if(g){std::cout<<g;for(int k=1;k<=8;++k)std::cout<<','<<moment[k];std::cout<<'\n';}
    }
}
