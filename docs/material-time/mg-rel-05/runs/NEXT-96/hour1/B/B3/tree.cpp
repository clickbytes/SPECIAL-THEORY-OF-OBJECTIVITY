// Passive TD replay. Only untreated incidence is required. Reverse contraction
// counts every terminal cut and each T stem together with their descendants.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <tuple>
#include <vector>

using I = std::int64_t;
struct Edge { int a,b,y; };
struct Star {
    int pos[3], n=0;
    void add(int i) {assert(n<3); pos[n++]=i;}
    void erase(int i) {
        for(int j=0;j<n;++j) if(pos[j]==i) {pos[j]=pos[--n]; return;}
        assert(false);
    }
};
constexpr int patch[2][6][2] = {
    {{0,2},{2,1},{2,3},{3,4},{4,5},{5,3}},
    {{0,2},{2,3},{3,5},{2,4},{4,5},{5,1}}
};
extern "C" void control(int steps,const int* start,const uint8_t* tags,const int* slots,
                        const double* inh,const double* flip,const double* neighbor,
                        uint8_t* births) {
    std::vector<Edge> edges(216+5*steps);
    std::vector<Star> stars(174+4*steps);
    auto put = [&](int i,Edge e){edges[i]=e; stars[e.a].add(i); stars[e.b].add(i);};
    auto erase = [&](int i){stars[edges[i].a].erase(i); stars[edges[i].b].erase(i);};
    for(int i=0;i<216;++i) put(i,{start[2*i],start[2*i+1],tags[i]});
    for(int t=0;t<steps;++t) {
        int i=slots[t],last=215+5*t,n=174+4*t;
        assert(0<=i && i<=last);
        Edge parent=edges[i];
        erase(i);
        int y=parent.y;
        if(inh[t]>=.5) {
            if(flip[t]<.25) y=1-y;
            else {
                int count=0, others[4];
                for(int v:{parent.a,parent.b}) {
                    auto& s=stars[v];
                    for(int j=0;j<s.n;++j) others[count++]=s.pos[j];
                }
                assert(0<count && count<=4);
                std::sort(others,others+count,[&](int a,int b){
                    return std::tie(edges[a].a,edges[a].b)<std::tie(edges[b].a,edges[b].b);
                });
                y=edges[others[int(neighbor[t]*count)]].y;
            }
        }
        births[t]=y;
        if(i!=last) {erase(last); put(i,edges[last]);}
        int v[6]={parent.a,parent.b,n,n+1,n+2,n+3};
        for(auto& child:patch[y]) put(last++,{v[child[0]],v[child[1]],y});
    }
}

// w = degree volume added under this slot. b,s,q = count, sum and
// sum of squares of left offsets x for its terminal separating cuts.
struct Node {
    I w=0,b=1,s=0,q=0;
    I products(I u,I volume) const {
        assert(u>=1 && u+w<volume);
        return b*u*(volume-u)+(volume-2*u)*s-q;
    }
};

extern "C" void contract(int steps,const int* slots,const uint8_t* births,
                         int rows,const int* cuts,I* output) {
    I m=216+5*steps;
    std::vector<Node> path(m);
    I common_b=0,common_s=0;
    for(int t=steps-1;t>=0;--t) {
        int last=215+5*t, i=slots[t];
        Node* child=path.data()+last;
        I w=10;
        for(int j=0;j<6;++j) w+=child[j].w;
        auto& a=child[0];
        auto& b=child[births[t]?5:1];
        I shift=w-b.w;
        Node merged={w,a.b+b.b,a.s+b.s+shift*b.b,
                     a.q+b.q+2*shift*b.s+shift*shift*b.b};
        if(!births[t]) {
            I right=7+child[3].w+child[4].w+child[5].w;
            common_b+=child[2].b;
            common_s+=child[2].products(2*m-right-child[2].w,2*m);
        }
        path[last]=path[i];
        path[i]=merged;
    }
    output[0]=output[2]=common_b;
    output[1]=output[3]=common_s;
    for(int r=0;r<rows;++r) {
        int arm=*cuts++,slot=*cuts++,u=*cuts++,size=*cuts++;
        for(int j=0;j<size;++j) u+=path[*cuts++].w;
        output[2*arm]+=path[slot].b;
        output[2*arm+1]+=path[slot].products(u,2*m);
    }
}
