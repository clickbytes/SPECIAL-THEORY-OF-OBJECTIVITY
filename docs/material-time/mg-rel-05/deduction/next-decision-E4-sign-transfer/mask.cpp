#include <algorithm>
#include <cstdint>
#include <vector>

extern "C" int mask64(int n,int m,const int32_t* edges,uint8_t* output){
    if(n<=0||m<=0)return -1;
    std::vector<int> offset(n+1,0);
    for(int j=0;j<m;++j){
        int u=edges[2*j],v=edges[2*j+1];
        if(u<0||u>=n||v<0||v>=n||u==v)return -2;
        offset[u+1]++;offset[v+1]++;
    }
    for(int i=1;i<=n;++i)offset[i]+=offset[i-1];
    std::vector<int> adjacent(2*m),cursor=offset;
    for(int j=0;j<m;++j){
        int u=edges[2*j],v=edges[2*j+1];
        adjacent[cursor[u]++]=v;adjacent[cursor[v]++]=u;
    }
    std::vector<int> disc(n,-1),low(n),parent(n,-1),size(n,1),order,stack,next=offset,diff(n+1,0);
    order.reserve(n);stack.reserve(n);
    disc[0]=low[0]=0;order.push_back(0);stack.push_back(0);
    int bridges=0;
    while(!stack.empty()){
        int u=stack.back();
        if(next[u]<offset[u+1]){
            int v=adjacent[next[u]++];
            if(v==parent[u])continue;
            if(disc[v]<0){
                parent[v]=u;disc[v]=low[v]=static_cast<int>(order.size());order.push_back(v);stack.push_back(v);
            }else low[u]=std::min(low[u],disc[v]);
        }else{
            stack.pop_back();
            int p=parent[u];
            if(p>=0){
                if(low[u]>disc[p]){
                    bridges++;
                    int start=disc[u],end=start+size[u];
                    if(size[u]<=n-size[u]&&size[u]<=64){diff[start]++;diff[end]--;}
                    else if(n-size[u]<=64){diff[0]++;diff[start]--;diff[end]++;diff[n]--;}
                }
                low[p]=std::min(low[p],low[u]);size[p]+=size[u];
            }
        }
    }
    if(static_cast<int>(order.size())!=n)return -3;
    int level=0;
    for(int i=0;i<n;++i){level+=diff[i];output[order[i]]=level>0;}
    return bridges;
}
