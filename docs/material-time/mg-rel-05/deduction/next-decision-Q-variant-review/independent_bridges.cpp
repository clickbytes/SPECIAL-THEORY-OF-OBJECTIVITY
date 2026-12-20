#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

int main(int argc,char **argv){
    if(argc!=2)throw std::runtime_error("binary input required");
    std::ifstream in(argv[1],std::ios::binary);
    int32_t n,m;
    in.read(reinterpret_cast<char*>(&n),4);
    in.read(reinterpret_cast<char*>(&m),4);
    if(!in||n<2||m<1)throw std::runtime_error("header");
    std::vector<std::array<int,3>> adj(n);
    std::vector<int> degree(n);
    std::set<std::pair<int,int>> unique;
    for(int i=0;i<m;i++){
        int a,b;
        in.read(reinterpret_cast<char*>(&a),4);
        in.read(reinterpret_cast<char*>(&b),4);
        if(!in||a<0||b<0||a>=n||b>=n||a==b||degree[a]>=3||degree[b]>=3)throw std::runtime_error("edge");
        if(!unique.insert({std::min(a,b),std::max(a,b)}).second)throw std::runtime_error("duplicate");
        adj[a][degree[a]++]=b;
        adj[b][degree[b]++]=a;
    }
    std::vector<int> tin(n,-1),low(n),parent(n,-1),size(n,1),cursor(n),stack{0};
    std::vector<std::pair<int,int>> cuts;
    tin[0]=low[0]=0;
    int visited=1,maxside=0;
    while(!stack.empty()){
        int v=stack.back();
        if(cursor[v]<degree[v]){
            int w=adj[v][cursor[v]++];
            if(w==parent[v])continue;
            if(tin[w]<0){
                parent[w]=v;
                tin[w]=low[w]=visited++;
                stack.push_back(w);
            }else low[v]=std::min(low[v],tin[w]);
        }else{
            stack.pop_back();
            int p=parent[v];
            if(p>=0){
                if(low[v]>tin[p]){
                    cuts.emplace_back(tin[v],size[v]);
                    maxside=std::max(maxside,std::min(size[v],n-size[v]));
                }
                low[p]=std::min(low[p],low[v]);
                size[p]+=size[v];
            }
        }
    }
    if(visited!=n)throw std::runtime_error("disconnected");
    std::vector<int> thresholds{16,64,256,1024,n/100,n/20,n/2};
    std::sort(thresholds.begin(),thresholds.end());
    thresholds.erase(std::unique(thresholds.begin(),thresholds.end()),thresholds.end());
    std::cout<<n<<" "<<m<<" "<<cuts.size()<<" "<<maxside<<"\n";
    for(int limit:thresholds){
        std::vector<int> diff(n+1);
        int count=0,current=0;
        for(auto c:cuts){
            int start=c.first,s=c.second;
            if(std::min(s,n-s)>limit)continue;
            if(s<=n-s){diff[start]++;diff[start+s]--;}
            else{diff[0]++;diff[start]--;diff[start+s]++;diff[n]--;}
        }
        for(int i=0;i<n;i++){current+=diff[i];if(current>0)count++;}
        std::cout<<limit<<" "<<count<<"\n";
    }
}
