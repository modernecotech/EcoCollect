"""Optional DuckDB export. CSVs remain the reference for comparing scientific results."""
import argparse
from pathlib import Path
import duckdb

def export(folder):
    with duckdb.connect() as con:
        for stem in ("annual","districts","disrupted-year","sensitivity"):
            relation = con.read_csv(str(folder/(stem+".csv")), header=True)
            target = folder/(stem+".parquet")
            relation.write_parquet(str(target),compression="zstd")
            assert relation.fetchall() == con.read_parquet(str(target)).fetchall()

if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder",type=Path,nargs="?",default=Path(__file__).resolve().parent/"results")
    export(ap.parse_args().folder)

