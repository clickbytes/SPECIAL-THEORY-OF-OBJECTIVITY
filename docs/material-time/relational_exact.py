"""Exact small labelled regular graph ensemble."""
from collections import Counter
import itertools,json, math
import numpy as np
from scipy.special import logsumexp

def enumerate_graphs(n,k):
    def rec(i,d,masks):
        if i==n:
            if all(x==0 for x in d):yield tuple(masks)
            return
        need=d[i]
        options=[j for j in range(i+1,n) if d[j]>0]
        if need>len(options):return
        for js in itertools.combinations(options,need):
            dd=d.copy();mm=masks.copy();dd[i]=0
            for j in js:dd[j]-=1;mm[i]|=1<<j;mm[j]|=1<<i
            if any(dd[j]>sum(dd[z]>0 for z in range(i+1,n) if z!=j) for j in range(i+1,n)):continue
            yield from rec(i+1,dd,mm)
    yield from rec(0,[k]*n,[0]*n)

def metrics(g,k):
    n=len(g);W=n*math.comb(k,2);Q=P=T3=0
    for i in range(n):
        for j in range(i+1,n):
            c=(g[i]&g[j]).bit_count();Q+=(2 if c==2 else (-c if c>=3 else 0));P+=math.comb(c,2)
            if g[i]>>j&1:T3+=c
    assert T3%3==0
    Q-=2*T3
    dist_sum=diam=0
    for i in range(n):
        reached=front=1<<i;d=0
        while front:
            nxt=0
            while front:
                b=front&-front;front^=b;nxt|=g[b.bit_length()-1]
            front=nxt&~reached
            if front:d+=1;dist_sum+=d*front.bit_count();reached|=front;diam=max(d,diam)
        if reached!=(1<<n)-1:return None
    return (Q,P,diam,dist_sum//2)

def run():
    data=[];sets=[]
    for k in [3,4]:
        graphs=set(enumerate_graphs(8,k));sets.append(graphs)
        hist=Counter(z for g in graphs if (z:=metrics(g,k)) is not None)
        assert all(all(x.bit_count()==k for x in g) for g in graphs)
        rows=[dict(Qnum=q,Pnum=p,diam=d,dist_sum=s,count=c) for (q,p,d,s),c in sorted(hist.items())]
        V=np.array(list(hist));cnt=np.array(list(hist.values()));W=8*math.comb(k,2)
        thermo=[]
        for i,model in enumerate(['Q','P']):
            scores=V[:,i]/W
            for beta in [0,.25,1,4,12]:
                lw=np.log(cnt)+beta*8*scores;w=np.exp(lw-logsumexp(lw))
                thermo.append(dict(model=model,beta=beta,mean_Q=float(w@V[:,0]/W),mean_P=float(w@V[:,1]/W),
                                   mean_diameter=float(w@V[:,2]),mean_distance=float(w@V[:,3]/28),
                                   prob_max=float(w[scores==scores.max()].sum())))
        maxima=[]
        for i,model in enumerate(['Q','P']):
            best=int(V[:,i].max());h=Counter()
            for row,c in hist.items():
                if row[i]==best:h[row[2]]+=c
            maxima.append(dict(model=model,numerator=best,score=best/W,count=sum(h.values()),diameter_hist=dict(h)))
        data.append(dict(k=k,total=len(graphs),connected=sum(hist.values()),hist=rows,thermo=thermo,maxima=maxima))
    full=255
    comp={tuple(full^x^(1<<i) for i,x in enumerate(g)) for g in sets[0]}
    return dict(schema=1,complement_equal=comp==sets[1],data=data)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
