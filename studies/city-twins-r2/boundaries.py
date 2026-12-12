"""Recompute municipal memberships from the published source GeoJSON."""
import csv
import json
import hashlib
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def in_ring(p,ring):
    x,y=p;inside=False
    for a,b in zip(ring,ring[1:]):
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:inside=not inside
    return inside

def build(path,output):
    raw=path.read_bytes();geo=json.loads(raw);rail=json.loads((ROOT/"metropolitan/inputs/rail.json").read_bytes())
    names=[]
    for f in geo["features"]:
        g=f["geometry"]; polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
        names.append((f["properties"].get("NAME") or f["properties"].get("اسم_البلدية") or "polygon-"+str(f["properties"]["OBJECTID"]),polys))
    rows=[]
    for sid,station in sorted(rail["network"]["stations"].items()):
        pt=station["coordinates"]
        hits=sorted(name for name,polys in names if any(in_ring(pt,poly[0]) and not any(in_ring(pt,h) for h in poly[1:]) for poly in polys))
        rows.append(dict(station_id=sid,membership="|".join(hits) or "outside",count=len(hits)))
    with output.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    return hashlib.sha256(raw).hexdigest()

if __name__=="__main__":
    print(build(Path(sys.argv[1]),Path(sys.argv[2])))

