"""Build a press figure and its plotted source table from the release records."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
cases=json.loads((ROOT/"results/comparison.json").read_bytes())
selected=[r for r in cases if r["stress"]=="disrupted"]
with (ROOT/"media/chart-data.csv").open("w",newline="") as f:
    fields=["id","city","option","queue_tonne_days","recovered_formal_t","tailpipe_co2_t"]
    w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");w.writeheader();w.writerows(selected)
fig,axes=plt.subplots(1,2,figsize=(10,4.8),layout="constrained")
for ax,city in zip(axes,("baghdad","kisumu")):
    items=[r for r in selected if r["city"]==city]
    bars=ax.bar(["Current","Rehabilitate","Expand"],[r["queue_tonne_days"] for r in items],color=["#7b7f78","#317c72","#213f50"])
    ax.bar_label(bars,labels=[f'{r["queue_tonne_days"]:,.0f}' for r in items],padding=4)
    ax.set(title=city.title()+" study area",ylabel="Tonnes waiting × days",ylim=(0,max(r["queue_tonne_days"] for r in items)*1.2))
    ax.spines[["top","right"]].set_visible(False)
fig.suptitle("Collection waiting during a simulated year with a closure",fontsize=15,fontweight="bold")
fig.supxlabel("2027 simulation • Separate local samples • Source: city-twins/2, disrupted cases",fontsize=9)
fig.savefig(ROOT/"media/collection-waiting.png",dpi=165)

