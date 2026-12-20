"""Check the first-feasible rule via undirected edge sets and BFS."""
from itertools import combinations


def first_feasible(edges, dist, rng):
    n = len(dist)
    def lengths(i,j):
        return dist[edges[i][0],edges[j][1]],dist[edges[j][0],edges[i][1]]

    def change(state, pairs):
        result = state.copy()
        for i,j in pairs:
            (a,b),(c,d) = edges[i],edges[j]
            result.remove(frozenset((a,b)))
            result.remove(frozenset((c,d)))
            result.update((frozenset((a,d)),frozenset((c,b))))
            if len(result)!=len(state):
                return None
            links = [[] for _ in range(n)]
            for u,v in result:
                links[u].append(v)
                links[v].append(u)
            seen={0}
            stack=[0]
            while stack:
                unseen=set(links[stack.pop()])-seen
                seen.update(unseen)
                stack.extend(unseen)
            if len(seen)!=n:
                return None
        return result

    pairs = [(i,j) for i,j in combinations(range(len(edges)),2)
             if len(set(edges[i]+edges[j]))==4 and all(2<=v<=4 for v in lengths(i,j))]
    rng.shuffle(pairs)
    local=far=set(map(frozenset,edges))
    counts=dict(overlap=0,local=0,length=0,far=0)
    used=set()
    groups=[]
    for _ in range(5):
        for (a,b),(c,d) in combinations(pairs,2):
            if used.intersection((a,b)):
                continue
            if len(set(edges[a]+edges[b]+edges[c]+edges[d]))!=8 or used.intersection((c,d)):
                counts['overlap']+=1
                continue
            local_next=change(local,((a,b),(c,d)))
            if local_next is None:
                counts['local']+=1
                continue
            for x,y in ((c,d),(d,c)):
                if min(*lengths(a,x),*lengths(b,y))<10:
                    counts['length']+=1
                    continue
                far_next=change(far,((a,x),(b,y)))
                if far_next is None:
                    counts['far']+=1
                    continue
                local,far=local_next,far_next
                used.update((a,b,c,d))
                groups.append(([a,b,c,d],[x,y,a,b] if x==c else [x,y,b,a]))
                break
            else:
                continue
            break
        else:
            raise ValueError('infeasible')
    return groups,counts,len(pairs)
