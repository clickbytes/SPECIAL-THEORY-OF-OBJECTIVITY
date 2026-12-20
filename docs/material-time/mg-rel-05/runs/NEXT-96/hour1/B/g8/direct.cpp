// Independent forward reconstruction with iterative low-link DFS.
// No compression, terminal cut inheritance or ancestral labels.
#include <cassert>
#include <cstdint>
#include <vector>
#include <algorithm>
struct Edge { int a,b; };
struct Star { int adjacent[3],degree=0; };
extern "C" void direct(int steps,const int* initial,const int* slots,
                         const uint8_t* births, std::int64_t* result) {
    std::vector<Edge> edges;
    edges.reserve(216+steps*5);
    for(int i=0;i<216;++i) edges.push_back({initial[2*i],initial[2*i+1]});
    int n=174;
    for(int t=0;t<steps;++t) {
        auto [u,v]=edges[slots[t]];
        edges[slots[t]]=edges.back();
        edges.pop_back();
        if(births[t]) edges.insert(edges.end(),{{u,n},{n,n+1},{n+1,n+3},{n,n+2},{n+2,n+3},{n+3,v}});
        else edges.insert(edges.end(),{{u,n},{n,v},{n,n+1},{n+1,n+2},{n+2,n+3},{n+3,n+1}});
        n+=4;
    }
    std::vector<Star> stars(n);
    for(auto [u,v]:edges){
        assert(stars[u].degree<3 && stars[v].degree<3);
        stars[u].adjacent[stars[u].degree++]=v;
        stars[v].adjacent[stars[v].degree++]=u;
    }
    std::vector<int> seen(n,-1),cursor(n),low(n),volume(n),parent(n,-1),stack;
    for(int i=0;i<n;++i) volume[i]=stars[i].degree;
    seen[0]=0;
    int clock=1;
    stack.push_back(0);
    std::int64_t b=0,s=0,total=2*edges.size();
    while(!stack.empty()){
        int u=stack.back();
        if(cursor[u]<stars[u].degree){
            int v=stars[u].adjacent[cursor[u]++];
            if(seen[v]<0) {
                parent[v]=u;
                seen[v]=low[v]=clock++;
                stack.push_back(v);
            } else if(v!=parent[u]) low[u]=std::min(low[u],seen[v]);
        } else {
            stack.pop_back();
            int v=parent[u];
            if(v>=0){
                if(low[u]>seen[v]) {++b; s+=volume[u]*(total-volume[u]);}
                low[v]=std::min(low[v],low[u]);
                volume[v]+=volume[u];
            }
        }
    }
    assert(clock==n && volume[0]==total);
    result[0]=b;
    result[1]=s;
}
