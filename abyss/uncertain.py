import random
from statistics import mean
from .currents import world,shortest

def reverse(graph):
    out={p:[] for p in graph}
    for p,edges in graph.items():
        for q,c in edges: out[q].append((p,c))
    return out

def trial(seed,size=10,budget=100,reserve=5,uncertainty=2,policy="robust",include_trace=False):
    if size<2 or budget<reserve or reserve<0 or uncertainty<0 or policy not in ("nominal","robust"):
        raise ValueError("invalid scenario")
    nominal,_=world(seed,size);rng=random.Random(seed+999)
    actual={p:{q:c+rng.randint(0,uncertainty) for q,c in edges} for p,edges in nominal.items()}
    plan={p:[(q,c+(uncertainty if policy=="robust" else 0)) for q,c in edges] for p,edges in nominal.items()}
    base=p=(0,0);back,parent=shortest(reverse(plan),base);visited={base};energy=budget
    exhausted=False
    phase="explore";trace=[]
    def snapshot():
        if include_trace:trace.append({"position":p,"energy":energy,"phase":phase})
    snapshot()
    def move(path):
        nonlocal p,energy,exhausted
        for q in path:
            cost=actual[p][q]
            if cost>energy: exhausted=True;return
            energy-=cost;p=q;visited.add(p);snapshot()
    while energy>0 and not exhausted:
        dist,prev=shortest(plan,p)
        options=[(c,q) for q,c in dist.items() if q not in visited and q in back and c+back[q]+reserve<=energy]
        if not options: break
        _,goal=min(options);path=[goal]
        while path[-1]!=p:path.append(prev[path[-1]])
        move(path[-2::-1])
    explored=len(visited)
    phase="return"
    while not exhausted and p!=base: move([parent[p]])
    result={"returned":p==base,"reserve_met":p==base and energy>=reserve,
            "explored":explored,"remaining_energy":energy,"exhausted":exhausted}
    if include_trace:result.update(trace=trace,free_cells=sorted(nominal))
    return result

def benchmark(seeds=30,steps=100):
    if seeds<1 or steps<10: raise ValueError("invalid benchmark size")
    rows=[{"seed":s,"uncertainty":u,"metrics":{p:trial(s,budget=steps,uncertainty=u,policy=p)
            for p in ("nominal","robust")}} for u in (0,1,2,4) for s in range(seeds)]
    return {"rows":rows,"summary":{str(u):{p:{m:mean(r["metrics"][p][m] for r in rows if r["uncertainty"]==u)
            for m in ("returned","reserve_met","explored","remaining_energy","exhausted")}
            for p in ("nominal","robust")} for u in (0,1,2,4)}}

if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description="Phase 3 stress benchmark")
    p.add_argument("--seeds",type=int,default=30)
    p.add_argument("--steps",type=int,default=100,help="energy budget per mission")
    p.add_argument("--output",type=Path,default=Path("results/phase3.json"))
    a=p.parse_args()
    result=benchmark(a.seeds,a.steps)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))
