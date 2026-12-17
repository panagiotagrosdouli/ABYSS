import argparse,csv,hashlib,io,json,math,urllib.request
from pathlib import Path
URL="https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?begin_date=20160401&end_date=20160403&station=CFR1624&product=currents&time_zone=gmt&units=metric&application=ABYSS_research&format=csv&bin=9"
def evaluate(data):
    reader=csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    rows=[];skipped=0
    for raw in reader:
        row={k.strip().lower():v.strip() for k,v in raw.items() if k and v}
        try:
            speed=float(row["speed"])/100
            direction=float(row["direction"])
            if not math.isfinite(speed) or not math.isfinite(direction) or speed<0:raise ValueError()
        except (ValueError,KeyError):skipped+=1;continue
        # Eastward current projection; fixed speed through water, seconds as energy proxy.
        u=speed*math.sin(math.radians(direction))
        v=1-abs(u)
        required=100/(1+u)+100/(1-u) if v>0 else None
        rows.append({"east_current_m_s":u,"round_trip_seconds":required,
                     "nominal_reserve_met":required is not None and required<=230,
                     "feasible":required is not None})
    if not rows:raise ValueError("no valid NOAA speed/direction records")
    return {"observations":len(rows),"skipped":skipped,"nominal_reserve_met":sum(r["nominal_reserve_met"] for r in rows),
            "infeasible":sum(not r["feasible"] for r in rows),"rows":rows}
def run():
    with urllib.request.urlopen(URL,timeout=60) as f:data=f.read(2000001)
    if len(data)>2000000:raise ValueError("file too large")
    return {"scope":"NOAA observed currents; hypothetical static-current round-trip time proxy, not vehicle energy",
            "source":URL,"sha256":hashlib.sha256(data).hexdigest(),"metrics":evaluate(data)}

def main():
    parser=argparse.ArgumentParser(description="Observed-current energy proxy replay")
    parser.add_argument("--output",type=Path,default=Path("results/external.json"))
    a=parser.parse_args();r=run();a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
    print(json.dumps({**r,"metrics":{k:v for k,v in r.get("metrics",{}).items() if k!="rows"}} if "metrics" in r else r,indent=2,allow_nan=False))
if __name__=="__main__":main()
