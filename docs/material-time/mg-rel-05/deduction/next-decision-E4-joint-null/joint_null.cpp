#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <vector>

using U=std::uint64_t;
using R=long double;
constexpr int cells=125,levels=4,groups=2560,references=2048,block=8;
constexpr std::uint32_t namespace_id=0x45344a4e;
constexpr std::array<int,levels> sizes{216,1296,7776,46656};
constexpr U unit=U(1)<<53;
struct Bits {U a=0,b=0;};
Bits operator^(Bits x,Bits y){return{x.a^y.a,x.b^y.b};}
struct Pair {int q,e;U qt,et;};
using Counts=std::array<std::array<unsigned,cells>,levels>;
using Moments=std::array<std::array<std::array<R,9>,levels>,cells>;
U threshold(int percent){return static_cast<U>(std::ceil(std::ldexp(double(percent)/100.,53)));}
bool get(Bits x,int i){return i<64 ? (x.a>>i)&1 : (x.b>>(i-64))&1;}
void set(Bits &x,int i){if(i<64)x.a|=U(1)<<i;else x.b|=U(1)<<(i-64);}
struct Counter {
    std::array<Bits,16> plane{};
    explicit Counter(Bits initial){plane[0]=initial;}
    void add(Bits mask,int shift){
        for(int i=shift;i<16 && (mask.a||mask.b);++i){
            Bits carry{mask.a&plane[i].a,mask.b&plane[i].b};
            plane[i]=plane[i]^mask;mask=carry;
        }
        assert(!mask.a&&!mask.b);
    }
    void subtract(Bits mask){
        for(int i=0;i<16 && (mask.a||mask.b);++i){
            Bits borrow{mask.a&~plane[i].a,mask.b&~plane[i].b};
            plane[i]=plane[i]^mask;mask=borrow;
        }
        assert(!mask.a&&!mask.b);
    }
    unsigned get_count(int i)const{
        unsigned total=0;for(int j=0;j<16;++j)if(get(plane[j],i))total|=1U<<j;return total;
    }
};
int choose(int n,int k){int v=1;for(int i=1;i<=k;++i)v=v*(n-i+1)/i;return v;}
R power(R x,int k){R v=1;for(int i=0;i<k;++i)v*=x;return v;}

struct Grid{
    std::array<Pair,cells> pair{};
    std::vector<U> qthreshold,ethreshold;
    std::vector<Bits> flip;
    Bits all;
    explicit Grid(const char* path){
        std::ifstream in(path);std::string line;std::getline(in,line);
        int i=0;
        while(std::getline(in,line)){
            std::replace(line.begin(),line.end(),',',' ');
            std::istringstream s(line);int q,e;s>>q>>e;
            assert(s && i<cells && q>=0&&q<=100&&e>=0&&e<=100);
            pair[i]={q,e,threshold(q),threshold(e)};
            qthreshold.push_back(pair[i].qt);ethreshold.push_back(pair[i].et);set(all,i);++i;
        }
        assert(i==cells);
        auto unique=[](auto& v){std::sort(v.begin(),v.end());v.erase(std::unique(v.begin(),v.end()),v.end());};
        unique(qthreshold);unique(ethreshold);
        for(unsigned iq=0;iq<=qthreshold.size();++iq){
            for(unsigned ie=0;ie<=ethreshold.size();++ie){
                Bits mask;
                for(int j=0;j<cells;++j){
                    auto qpos=std::lower_bound(qthreshold.begin(),qthreshold.end(),pair[j].qt)-qthreshold.begin();
                    auto epos=std::lower_bound(ethreshold.begin(),ethreshold.end(),pair[j].et)-ethreshold.begin();
                    if(qpos<iq && epos>=ie)set(mask,j);
                }
                flip.push_back(mask);
            }
        }
    }
    Bits flip_mask(U u,U v)const{
        auto qi=std::upper_bound(qthreshold.begin(),qthreshold.end(),u)-qthreshold.begin();
        auto ei=std::upper_bound(ethreshold.begin(),ethreshold.end(),v)-ethreshold.begin();
        return flip[qi*(ethreshold.size()+1)+ei];
    }
};

Moments moments(const Grid& grid){
    Moments result{};
    for(int c=0;c<cells;++c){
        const auto p=grid.pair[c];
        const R f=R(unit-p.qt)/unit*(R(p.et)/unit);
        std::array<R,9> m{},km{};m.fill(1);
        for(int k=0;k<=8;++k)km[k]=(1-f)*power(5,k)+f*power(-7,k);
        int level=0;
        for(int M=1;M<sizes.back();M+=5){
            auto previous=m;
            std::array<R,9> a{},b{};a[0]=b[0]=1;
            for(int k=1;k<=8;++k){a[k]=a[k-1]*R(M)/(M+5);b[k]=b[k-1]/(M+5);}
            for(int k=1;k<=8;++k){
                R value=0;
                for(int j=0;j<=k;++j)value+=choose(k,j)*a[k-j]*b[j]*km[j]*previous[k-j+(j%2)];
                m[k]=value;
            }
            if(M+5==sizes[level]){
                if(f==0)m.fill(1);
                result[c][level]=m;
                ++level;
            }
        }
        assert(level==levels);
    }
    return result;
}

Counts simulate(const Grid& grid,std::uint32_t h,bool control=false){
    std::seed_seq parent_seed{namespace_id,h,std::uint32_t(0)},branch_seed{namespace_id,h,std::uint32_t(1)};
    std::mt19937_64 parents(parent_seed),branch(branch_seed);
    std::vector<Bits> edges;edges.reserve(sizes.back());edges.push_back(grid.all);
    Counter count(grid.all);
    std::vector<std::vector<unsigned char>> unpacked;
    if(control)unpacked.assign(cells,std::vector<unsigned char>(1,1));
    Counts values{};
    int level=0;
    for(int M=1;M<sizes.back();M+=5){
        int slot=std::uniform_int_distribution<int>(0,M-1)(parents);
        U u=branch()>>11,v=branch()>>11;
        Bits old=edges[slot],birth=old^grid.flip_mask(u,v);
        count.subtract(old);count.add(birth,1);count.add(birth,2);
        edges[slot]=edges.back();edges.pop_back();
        for(int j=0;j<6;++j)edges.push_back(birth);
        if(control && M<1296){
            for(int c=0;c<cells;++c){
                auto& tags=unpacked[c];
                unsigned parent=tags[slot];
                unsigned child=parent^unsigned(u>=grid.pair[c].qt&&v<grid.pair[c].et);
                assert(parent==get(old,c)&&child==get(birth,c));
                tags[slot]=tags.back();tags.pop_back();
                for(int j=0;j<6;++j)tags.push_back(child);
                unsigned sum=0;for(auto tag:tags)sum+=tag;
                assert(sum==count.get_count(c));
            }
        }
        if(M+5==sizes[level]){
            for(int c=0;c<cells;++c){
                unsigned C=count.get_count(c);
                assert(C<=unsigned(M+5));
                if(grid.pair[c].qt==unit||grid.pair[c].et==0)assert(C==unsigned(M+5));
                values[level][c]=C;
            }
            ++level;
        }
    }
    assert(level==levels);
    return values;
}

int main(int argc,char** argv){
    assert(argc==4);
    Grid grid(argv[1]);
    auto m=moments(grid);
    std::ofstream moments_out(argv[2]),stats(argv[3]);
    moments_out<<std::setprecision(20)<<"q,epsilon,g,M";
    for(int k=1;k<=8;++k)moments_out<<",m"<<k;
    moments_out<<'\n';
    for(int c=0;c<cells;++c)for(int g=0;g<levels;++g){
        moments_out<<grid.pair[c].q<<','<<grid.pair[c].e<<','<<g+3<<','<<sizes[g];
        for(int k=1;k<=8;++k)moments_out<<','<<m[c][g][k];
        moments_out<<'\n';
    }
    for(std::uint32_t h=1;h<=4;++h)simulate(grid,100000+h,true);
    stats<<std::setprecision(20)<<"role,group,statistic,q,epsilon,g,power,count_fingerprint\n";
    constexpr std::array<int,3> powers{1,2,4};
    for(int group=0;group<groups;++group){
        std::array<std::array<std::array<R,3>,levels>,cells> sums{};
        U fingerprint=1469598103934665603ULL;
        for(int sample=0;sample<block;++sample){
            auto values=simulate(grid,group*block+sample+1);
            for(int g=0;g<levels;++g)for(int c=0;c<cells;++c){
                unsigned C=values[g][c];
                fingerprint=(fingerprint^C)*1099511628211ULL;
                R x=2*R(C)/sizes[g]-1;
                for(int j=0;j<3;++j)sums[c][g][j]+=power(x,powers[j]);
            }
        }
        R maximum=-1;
        int cell=0,level=0,which=0;
        for(int c=0;c<cells;++c){
            if(grid.pair[c].qt==unit||grid.pair[c].et==0)continue;
            for(int g=0;g<levels;++g)for(int j=0;j<3;++j){
                int k=powers[j];
                R variance=m[c][g][2*k]-m[c][g][k]*m[c][g][k];
                assert(variance>0);
                R score=std::abs(sums[c][g][j]/block-m[c][g][k])/std::sqrt(variance/block);
                if(score>maximum){maximum=score;cell=c;level=g;which=k;}
            }
        }
        stats<<(group<references?"reference":"validation")<<','<<group<<','<<maximum<<','
             <<grid.pair[cell].q<<','<<grid.pair[cell].e<<','<<level+3<<','<<which<<','<<fingerprint<<'\n';
        if(group%128==127)std::cerr<<"joint groups "<<group+1<<"/"<<groups<<'\n';
    }
}
