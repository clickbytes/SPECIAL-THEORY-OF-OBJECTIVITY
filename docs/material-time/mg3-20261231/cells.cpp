// Periodic link assignments, labelled fields. g++ -O3 -std=c++17 cells.cpp -o cells
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Z = __int128; // absolute polynomial sum bounded by 2*(202*52*10)^6
using Poly = vector<Z>;
using word = string;
int n;
vector<int> power3;
const int resistance[] = {100, 25, 4};

int code(const word &s) {
    int value=0;
    for(char c:s) value=3*value+c-'0';
    return value;
}

Poly trace(const word &s) {
    Poly result(n+1);
    for(int col=0;col<2;col++) {
        Poly u(n+1),f(n+1);
        u[0]=(col==0); f[0]=(col==1);
        for(char c:s) {
            for(int j=n;j>=1;j--) f[j]-=u[j-1];
            for(int j=0;j<=n;j++) u[j]+=resistance[c-'0']*f[j];
        }
        for(int j=0;j<=n;j++) result[j]+=(col==0?u[j]:f[j]);
    }
    assert(result[0]==2 && result[1]==-43*n*n);
    return result;
}

set<int> orbit(word s) {
    set<int> codes;
    for(int t=0;t<2;t++) {
        for(int i=0;i<n;i++) {
            codes.insert(code(s));
            rotate(s.begin(),s.begin()+1,s.end());
        }
        reverse(s.begin(),s.end());
    }
    return codes;
}
word decode(int value) {
    word s(n,'0');
    for(int j=n-1;j>=0;j--) {s[j]+=value%3;value/=3;}
    return s;
}

long long choose(int a,int b) {
    long long t=1;
    for(int i=1;i<=b;i++) t=t*(a-i+1)/i;
    return t;
}

int main(int argc,char **argv) {
    n=argc==2?stoi(argv[1]):6;
    if(n<3 || n%3 || n>18) return 2;
    int m=n/3;
    power3={1};
    for(int i=1;i<=n;i++) power3.push_back(3*power3.back());
    // Each balanced word is assigned to its dihedral representative.
    vector<int> idx(power3[n],-1),sizes;
    vector<word> reps;
    vector<Poly> polys;
    word s=word(m,'0')+word(m,'1')+word(m,'2');
    long long assigned=0;
    do {
        if(idx[code(s)]>=0) continue;
        auto o=orbit(s);
        int id=reps.size();
        for(int z:o) {assert(idx[z]<0);idx[z]=id;}
        sizes.push_back(o.size());
        assigned+=o.size();
        reps.push_back(s);
        polys.push_back(trace(s));
    } while(next_permutation(s.begin(),s.end()));
    assert(assigned==choose(n,m)*choose(2*m,m));
    // The second row can choose either of the two remaining letters per column.
    // Balance requires equally many cyclic successors in each first-row class.
    vector<long long> counts(n+1);
    vector<string> witness(n+1);
    long long total=0,unrelated=0,per=0;
    string other;
    for(int k=0;k<=m;k++) {
        long long a=choose(m,k);
        per+=a*a*a;
    }
    for(int a=0;a<(int)reps.size();a++) {
        array<vector<int>,3> pos;
        int start=0;
        for(int i=0;i<n;i++) {
            int v=reps[a][i]-'0';
            int p=power3[n-1-i];
            start+=((v+2)%3)*p;
            pos[v].push_back((((v+1)%3)-((v+2)%3))*p);
        }
        int both=3*((power3[n]-1)/2)-code(reps[a]);
        array<array<vector<int>,7>,3> delta;
        for(int h=0;h<3;h++) for(int mask=0;mask<(1<<m);mask++) {
            int sum=0;
            for(int i=0;i<m;i++) if(mask&(1<<i)) sum+=pos[h][i];
            delta[h][__builtin_popcount(mask)].push_back(sum);
        }
        for(int k=0;k<=m;k++) for(int x:delta[0][k]) for(int y:delta[1][k])
        for(int z:delta[2][k]) {
            int v=start+x+y+z,b=idx[v],c=idx[both-v];
            assert(b>=0 && c>=0);
            int j=2;
            while(j<=n && polys[a][j]==polys[b][j] && polys[a][j]==polys[c][j]) j++;
            if(j>n) j=0;
            auto example=[&](){return reps[a]+" "+decode(v)+" "+decode(both-v);};
            if(witness[j].empty()) witness[j]=example();
            counts[j]+=sizes[a];
            total+=sizes[a];
            if(!j && (a!=b||a!=c)) {
                unrelated+=sizes[a];
                if(other.empty()) other=example();
            }
        }
    }
    assert(total==assigned*per);
    cout<<"n "<<n<<" words "<<assigned<<" orbits "<<reps.size()<<" triples "<<total<<"\n";
    for(int j=0;j<=n;j++) if(counts[j])
        cout<<(j?"first":"equal")<<" "<<j<<" "<<counts[j]<<" "<<witness[j]<<"\n";
    cout<<"unrelated "<<unrelated;
    if(unrelated) cout<<" "<<other;
    cout<<"\n";
}
