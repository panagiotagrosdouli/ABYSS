import random

def distance(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

def explore(seed=42,budget=60,size=10,reserve=5,aware=True):
    if budget<0 or size<1 or reserve<0 or (aware and budget<reserve):
        raise ValueError("invalid energy configuration")
    rng=random.Random(seed)
    base=p=(0,0);visited={p};energy=budget
    costs={(x,y):rng.randint(1,3) for x in range(size) for y in range(size)}
    trace=[p]
    while energy>0 and len(trace)<size*size*4:
        x,y=p
        candidates=[q for q in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
                    if q in costs and q not in visited and costs[q]<=energy]
        if aware:
            candidates=[q for q in candidates if energy-costs[q]>=3*distance(q,base)+reserve]
        if not candidates:
            break
        p=min(candidates,key=lambda q:(costs[q],q))
        energy-=costs[p];visited.add(p);trace.append(p)
    explored=len(visited)
    while p!=base:
        x,y=p
        q=(x-1,y) if x else (x,y-1)
        if costs[q]>energy:
            break
        energy-=costs[q];p=q;trace.append(p)
    return {"returned":p==base,"remaining_energy":energy,"explored":explored,
            "reserve_met":p==base and energy>=reserve,"trace":trace}

def trial(seed=42,steps=100):
    if steps<1:
        raise ValueError("steps must be positive")
    results={}
    for name,aware in [("greedy",False),("reserve_aware",True)]:
        rows=[explore(seed+i,aware=aware) for i in range(steps)]
        results[name]={"trials":steps,"returns":sum(r["returned"] for r in rows),
                       "reserve_met":sum(r["reserve_met"] for r in rows),
                       "mean_explored":sum(r["explored"] for r in rows)/steps}
    return results
