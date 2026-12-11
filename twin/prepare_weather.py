"""Reduce pinned 2025 Baghdad airport GSOD and Meteostat archives to daily maximum temperatures."""
import csv
from datetime import date, timedelta
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys

DATA = Path(__file__).parent / "data"


def weather(gsod, meteostat):
    rows = csv.DictReader(io.StringIO(gsod.decode()))
    observations = {row["DATE"]: row for row in rows if row["STATION"] == "40650099999" and float(row["MAX"]) != 9999.9}
    models = {date(int(r["year"]), int(r["month"]), int(r["day"])).isoformat(): r
              for r in csv.DictReader(io.StringIO(gzip.decompress(meteostat).decode()))}
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["date", "tmax_c", "source", "model_tmax_c"])
    for day in range(365):
        key = (date(2025, 1, 1) + timedelta(days=day)).isoformat()
        model = models[key]
        if model["tmax_source"] != "dwd_mosmix":
            raise ValueError(f"unexpected gap-fill source on {key}")
        value = float(model["tmax"])
        source = "Meteostat/DWD MOSMIX"
        if key in observations:
            value = (float(observations[key]["MAX"]) - 32) * 5 / 9
            source = "NOAA GSOD hourly-derived" if observations[key]["MAX_ATTRIBUTES"] == "*" else "NOAA GSOD"
        writer.writerow([key, f"{value:.2f}", source, model["tmax"]])
    return output.getvalue()


if __name__ == "__main__":
    gsod, model = [Path(arg).read_bytes() for arg in sys.argv[1:]]
    sources = json.loads((DATA / "sources.json").read_bytes())["weather"]
    for raw, key in ((gsod, "gsod_sha256"), (model, "meteostat_sha256")):
        if hashlib.sha256(raw).hexdigest() != sources[key]:
            raise ValueError(f"upstream dataset differs from the pinned {key}")
    print(weather(gsod, model), end="")
