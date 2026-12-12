"""Estimate travel over generalised mapped roads using only explicitly shared vertices."""
import gzip
import heapq
import json
import math
from collections import defaultdict

def km(a,b):
    scale=math.cos(math.radians((a[1]+b[1])/2))
    return 111.195*math.hypot((a[0]-b[0])*scale,a[1]-b[1])

def route_matrix(map_file, labels):
    with gzip.open(map_file) as stream:
        geo=json.load(stream)
    graph=defaultdict(dict)
    for feature in geo["roads"]:
        geom=feature["geometry"]
        lines=geom["coordinates"] if geom["type"]=="MultiLineString" else [geom["coordinates"]]
        for line in lines:
            points=[tuple(round(x,6) for x in xy) for xy in line]
            for a,b in zip(points,points[1:]):
                if a!=b:
                    graph[a][b]=graph[b][a]=km(a,b)
    places={}
    for f in geo["places"]:
        for k in ("name","name:en","name:ar"):
            if k in f["properties"]:places[f["properties"][k]]=f["geometry"]["coordinates"]
    missing=set(labels)-places.keys()
    if missing:raise ValueError(f"Place missing from map: {missing}")
    # Prefer a common component that minimises the largest connector, then total connectors.
    unseen=set(graph); best=None
    while unseen:
        root=min(unseen);stack=[root];unseen.remove(root);comp=[root]
        while stack:
            here=stack.pop()
            for n in graph[here]:
                if n in unseen:unseen.remove(n);stack.append(n);comp.append(n)
        if len(comp)<8:continue
        closest={k:min(comp,key=lambda n:(km(places[k],n),n)) for k in labels}
        dist={k:km(places[k],v) for k,v in closest.items()}
        rank=(max(dist.values()),sum(dist.values()),root)
        if best is None or rank<best[0]:best=(rank,closest,dist)
    if best is None:raise ValueError("No connected road component")
    _,nodes,offsets=best
    matrix={}
    for orig,start in nodes.items():
        previous={};dist={start:0};queue=[(0,start)]
        while queue:
            g,n=heapq.heappop(queue)
            if g>dist[n]:continue
            for v,w in graph[n].items():
                candidate=g+w
                if candidate<dist.get(v,math.inf):
                    dist[v]=candidate;previous[v]=n;heapq.heappush(queue,(candidate,v))
        matrix[orig]={k:dict(network_km=round(dist[v],5),origin_connector_km=round(offsets[orig],5),
                              destination_connector_km=round(offsets[k],5),km=round(dist[v]+offsets[k]+offsets[orig],5))
                      for k,v in nodes.items() if k!=orig}
        for label,route in matrix[orig].items():
            dest=nodes[label]; trace=[dest]
            while dest!=start:
                dest=previous[dest];trace.append(dest)
            route["coordinates"]=[places[orig],*reversed(trace),places[label]]
    return dict(matrix=matrix,points={k:places[k] for k in labels},snapped={k:list(v) for k,v in nodes.items()},
                longest_connector_km=round(max(offsets.values()),4),attribution=geo["attribution"],
                interpretation="Bidirectional generalised road geometry plus measured straight connectors. Speeds and stops are assumptions; road legality, gates, grade separation and turn restrictions are unresolved.")

