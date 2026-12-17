import heapq
import random
from statistics import mean

def shortest(graph,start):
    distances={start:0}
    prev={}
    queue=[(0,start)]
    while queue:
        d,p=heapq.heappop(queue)
        if d!=distances[p]: continue
        for n,cost in graph[p]:
            nd=d+cost
            if nd<distances.get(n,float("inf")):
                distances[n]=nd;prev[n]=p
                heapq.heappush(queue,(nd,n))
    return distances,prev

def world(seed,size):
    rng=random.Random(seed)
    cells={(x,y) for x in range(size) for y in range(size) if x==0 or y==0 or rng.random()>0.12}
    graph={p:[] for p in sorted(cells)}
    for x,y in graph:
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if q in graph:
                graph[(x,y)].append((q,rng.randint(1,4)+(q[0]>x)))
    reverse={p:[] for p in graph}
    for p,edges in graph.items():
        for q,c in edges: reverse[q].append((p,c))
    return graph,reverse

def explore(seed=0,size=10,budget=80,reserve=5,policy="exact"):
    if size<2 or budget<reserve or reserve<0 or policy not in ("greedy","bound","exact"):
        raise ValueError("invalid configuration")
    graph,reverse=world(seed,size)
    base=p=(0,0)
    back,parent=shortest(reverse,base)
    # A shortest path in number of edges gives a conservative upper bound
    # because every directed edge costs at most five units.
    unit={u:[(v,1) for v,_ in edges] for u,edges in reverse.items()}
    hops,_=shortest(unit,base)
    visited={p};energy=budget;trace=[p]
    while energy>0:
        dist,prev=shortest(graph,p)
        options=[]
        for q,cost in dist.items():
            if q in visited or q not in back or cost>energy: continue
            required=back[q] if policy=="exact" else 5*hops[q] if policy=="bound" else 0
            if cost+required+(reserve if policy!="greedy" else 0)<=energy:
                options.append((cost,q))
        if not options: break
        cost,q=min(options)
        path=[q]
        while path[-1]!=p: path.append(prev[path[-1]])
        trace.extend(path[-2::-1]);visited.update(path);energy-=cost;p=q
    while p!=base:
        q=parent[p]
        cost=next(c for n,c in graph[p] if n==q)
        if cost>energy: break
        energy-=cost;p=q;trace.append(p)
    return {"returned":p==base,"reserve_met":p==base and energy>=reserve,
            "explored":len(visited),"remaining_energy":energy,"trace":trace}

def benchmark(seeds=30,steps=100):
    if seeds<1 or steps<10: raise ValueError("invalid seeds or budget")
    policies=("greedy","bound","exact")
    rows=[{"seed":s,"budget":steps,"metrics":{p:explore(s,budget=steps,policy=p) for p in policies}} for s in range(seeds)]
    return {"rows":rows,"summary":{p:{m:mean(r["metrics"][p][m] for r in rows)
            for m in ("returned","reserve_met","explored","remaining_energy")} for p in policies}}

if __name__=="__main__":
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description="Multi-seed synthetic benchmark")
    parser.add_argument("--seeds",type=int,default=30)
    parser.add_argument("--steps",type=int,default=100,help="energy budget per mission")
    parser.add_argument("--output",type=Path,default=Path("results/advanced.json"))
    args=parser.parse_args()
    result=benchmark(args.seeds,args.steps)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))
