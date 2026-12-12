"""Rebuild the press figure using matplotlib with offline files."""
import argparse
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT=Path(__file__).resolve().parent
def generate(folder):
    cfg=json.loads((ROOT/"scenario.json").read_bytes())
    with (folder/"annual.csv").open() as f:
        annual=list(csv.DictReader(f))
    with (folder/"disrupted-year.csv").open() as f:
        daily=list(csv.DictReader(f))
    fig,(top,lower)=plt.subplots(2,1,figsize=(9,6.4),layout="constrained")
    for option,text,color in [("metro_8y","Eight-year build","#187569"),("metro_12y","Twelve-year build","#97470d")]:
        data=[r for r in annual if r["option"]==option]
        top.plot([int(r["year"]) for r in data],[float(r["net_public_cash_usd"])/1e9 for r in data],color=color,label=text,linewidth=2)
    top.axhline(cfg["assumptions"]["annual_budget_usd"]/1e9,color="#424c51",linestyle=":",label="Assumed annual budget")
    top.set(title="Annual public cash required for the full Baghdad railway and collection service",ylabel="Billion USD, 2026 prices")
    top.legend(fontsize=9,ncols=3)
    for option,text,color in [("reference","Reference collection","#97470d"),("recovery","Improved recovery","#187569")]:
        data=[r for r in daily if r["option"]==option and "-07-" in r["date"]]
        lower.plot([int(r["date"][-2:]) for r in data],[float(r["closing_queue_t"])/1000 for r in data],color=color,label=text,linewidth=2)
    lower.axvspan(10,16,color="gray",alpha=.12,label="Receiving closure")
    lower.set(title="How much material remains in the queue during the simulated closure?",xlabel="Day of July 2028",ylabel="Thousand tonnes")
    lower.legend(fontsize=9)
    for ax in (top,lower):
        ax.grid(axis="y",alpha=.2)
        ax.spines[["top","right"]].set_visible(False)
    fig.suptitle("Baghdad • Conditional simulation",fontsize=16,fontweight="bold")
    fig.savefig(folder/"baghdad-comparison.png",dpi=160)
    plt.close(fig)

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("folder",type=Path,nargs="?",default=ROOT/"results")
    generate(ap.parse_args().folder)

