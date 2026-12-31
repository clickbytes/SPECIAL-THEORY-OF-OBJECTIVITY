// Second census, by balanced necklaces and pair-coefficient buckets.
// g++ -std=c++17 -O3 -Wall collision.cpp -o collision
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <string>
using namespace std;
using Long=long long;
using Z=__int128;
using Poly=array<Z,22>;
int n,m,mask;
const int r[3]={100,25,4};
struct Row {int a,b;};
int last(Row x) {return mask^(x.a|x.b);}
int digit(Row x,int i) {return x.a>>i&1?0:(x.b>>i&1?1:2);}
Row rotate1(Row x) {
    return {((x.a<<1)&mask)+(x.a>>(n-1)),((x.b<<1)&mask)+(x.b>>(n-1))};
}
Row reverse1(Row x) {
    Row y{0,0};
    for(int i=0;i<n;i++) {
        y.a=2*y.a+((x.a>>i)&1);
        y.b=2*y.b+((x.b>>i)&1);
    }
    return y;
}
bool same(Row x,Row y) {return x.a==y.a && x.b==y.b;}
string display(Row x) {
    string s;
    for(int i=0;i<n;i++) s+=char('0'+digit(x,i));
    return s;
}
int orbitSize(Row x) {
    Row y=x,z=reverse1(x);
    bool doubled=true;
    int p=0;
    do{
        if(same(z,y)) doubled=false;
        y=rotate1(y);
        p++;
    }while(!same(y,x));
    return doubled?2*p:p;
}
bool related(Row a,Row b) {
    Row y=a,z=reverse1(a);
    do {
        if(same(y,b)||same(z,b)) return true;
        y=rotate1(y);
        z=rotate1(z);
    }while(!same(y,a));
    return false;
}
int second(Row x){
    // sum r_i*r_j*(j-i)*(n-j+i), i<j, accumulated by distance moments
    Long tot=0,s=0,s1=0,s2=0;
    for(int j=0;j<n;j++){
        Long b=r[digit(x,j)];
        tot+=b*((n*j-j*j)*s+(2*j-n)*s1-s2);
        s+=b;s1+=b*j;s2+=b*j*j;
    }
    assert(tot>0&&tot<2147483647);
    return int(tot);
}
Poly tr(Row x) {
    Poly t{};
    for(int k:{0,1}){
        Poly u{},f{};
        u[0]=1-k;f[0]=k;
        for(int i=0;i<n;i++) {
            int b=r[digit(x,i)];
            for(int j=i+1;j>0;--j) {
                f[j]-=u[j-1];u[j]+=b*f[j];
            }
            u[0]+=b*f[0];
        }
        for(int j=0;j<=n;j++) t[j]+=k?f[j]:u[j];
    }
    assert(t[2]==second(x)&&t[0]==2&&t[1]==-43*n*n);
    return t;
}
struct Record {int key;Row row;int weight;};
vector<Record> rows;
int digits[22],used[3];
// Generate the least cyclic word by extending a prenecklace, then filter mirrors.
void generate(int pos,int period) {
    if(pos>n) {
        if(n%period) return;
        for(int a=1;a<=n;a++) {
            for(int i=0;i<n;i++) {
                int d=digits[1+(a-1-i+n)%n]-digits[1+i];
                if(d<0) return;
                if(d>0) break;
            }
        }
        Row x{0,0};
        for(int i=0;i<n;i++) {
            if(digits[i+1]==0) x.a|=1<<i;
            if(digits[i+1]==1) x.b|=1<<i;
        }
        rows.push_back({second(x),x,orbitSize(x)});
        return;
    }
    int begin=digits[pos-period];
    for(int a=begin;a<3;a++) if(used[a]<m){
        used[a]++;digits[pos]=a;
        generate(pos+1,a==begin?period:pos);
        used[a]--;
    }
}
Long choose(int a,int b) {
    Long t=1;
    for(int i=1;i<=b;i++) t=t*(a-i+1)/i;
    return t;
}
string canonical(Row x,Row y,Row z){
    string best;
    for(int e=0;e<2;e++){
        for(int i=0;i<n;i++){
            array<string,3>w={display(x),display(y),display(z)};
            sort(w.begin(),w.end());
            auto t=w[0]+" "+w[1]+" "+w[2];
            if(best.empty()||t<best) best=t;
            x=rotate1(x);y=rotate1(y);z=rotate1(z);
        }
        x=reverse1(x);y=reverse1(y);z=reverse1(z);
    }
    return best;
}
int main(int argc,char **argv){
    n=argc==2?stoi(argv[1]):6;
    if(n%3||n<3||n>21)return 2;
    m=n/3;mask=(1<<n)-1;
    Long wordcount=choose(n,m)*choose(2*m,m),per=0;
    for(int i=0;i<=m;i++){
        Long c=choose(m,i);
        per+=c*c*c;
    }
    rows.reserve(wordcount/(2*n)+100000);
    generate(1,1);
    sort(rows.begin(),rows.end(),[](auto a,auto b){return a.key<b.key;});
    Long assigned=0,total=wordcount*per,other=0;
    map<int,Long> hist;
    map<pair<int,string>,Long> late;
    hist[2]=total;
    size_t end=0;
    for(size_t start=0;start<rows.size();start=end){
        end=start+1;
        while(end<rows.size()&&rows[end].key==rows[start].key)end++;
        for(size_t i=start;i<end;i++){
            Row x=rows[i].row;
            int w=rows[i].weight;
            assigned+=w;
            for(size_t j=start;j<end;j++){
                Row y=rows[j].row;
                Row initial=y;
                for(int l=0;l<rows[j].weight;l++){
                    if(l && same(y,initial)) y=reverse1(y);
                    if(!(x.a&y.a)&&!(x.b&y.b)&&!(last(x)&last(y))){
                        Row z{mask^(x.a|y.a),mask^(x.b|y.b)};
                        if(second(z)==rows[i].key){
                            auto a=tr(x),b=tr(y),c=tr(z);
                            int d=3;
                            while(d<=n&&a[d]==b[d]&&a[d]==c[d])d++;
                            if(d>n)d=0;
                            hist[2]-=w;hist[d]+=w;
                            if(d>=4) late[{d,canonical(x,y,z)}]+=w;
                            if(!d&&(!related(x,y)||!related(x,z))){
                                other+=w;late[{0,canonical(x,y,z)}]+=w;
                            }
                        }
                    }
                    y=rotate1(y);
                }
            }
        }
    }
    assert(assigned==wordcount);
    cout<<"n "<<n<<" words "<<assigned<<" orbits "<<rows.size()<<" triples "<<total<<"\n";
    for(auto &k:hist) if(k.second)cout<<"coefficient "<<k.first<<" "<<k.second<<"\n";
    cout<<"unrelated "<<other<<"\n";
    for(auto &k:late)cout<<"orbit "<<k.first.first<<" "<<k.second<<" "<<k.first.second<<"\n";
}
