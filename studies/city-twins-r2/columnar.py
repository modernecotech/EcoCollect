"""Create typed Parquet tables for numerical analysis and check row parity with CSV originals."""
import csv
import gzip
from pathlib import Path
import duckdb
ROOT=Path(__file__).resolve().parent

def main():
    source=ROOT/"results";dest=ROOT/"analytics";dest.mkdir(exist_ok=True)
    with duckdb.connect() as db:
        for table in ("daily","trips","invoices","transfers"):
            glob=str(source/"*"/(table+".csv.gz"))
            query="""SELECT regexp_extract(filename, '/([^/]+)/[^/]+$', 1) AS scenario_id, * EXCLUDE(filename)
                     FROM read_csv_auto(?, filename=true, union_by_name=true, header=true) ORDER BY ALL"""
            relation=db.sql(query,params=[glob])
            target=dest/(table+".parquet");relation.write_parquet(str(target),compression="zstd")
            original=relation.fetchall();reloaded=db.read_parquet(str(target)).fetchall()
            assert original==reloaded,(table,len(original),len(reloaded))
        for table in ("accounts","weather-holdout","decision-thresholds","sensitivity","capacity","rail-phases","workload","supplier-months"):
            rel=db.read_csv(str(source/(table+".csv")),header=True)
            path=dest/(table+".parquet");rel.write_parquet(str(path),compression="zstd")
            assert rel.fetchall()==db.read_parquet(str(path)).fetchall()
    print("All twelve Parquet exports preserve every parsed row and column.")
if __name__=="__main__":main()

