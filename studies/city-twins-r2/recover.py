"""Exercise two local, isolated PostgreSQL clusters, HTTP reads, replay, rollback and restoration."""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from urllib.request import urlopen
from publication_db import SCHEMA,promote,get,http_server,sql

ROOT=Path(__file__).resolve().parent
def digest(value):return hashlib.sha256(value).hexdigest()

@contextmanager
def cluster(root):
    root.mkdir();sock=root/"s";sock.mkdir(mode=0o700);db=root/"db"
    # Trust is scoped to this private temporary socket directory. No TCP listener is created.
    env=dict(os.environ,PGHOST=str(sock),PGPORT="54873",PGUSER="study_admin",PGDATABASE="postgres")
    subprocess.run(["initdb","-D",str(db),"-U","study_admin","--auth-local=trust","--auth-host=reject","--no-locale","-E","UTF8"],stdout=subprocess.DEVNULL,check=True)
    subprocess.run(["pg_ctl","-D",str(db),"-l",str(root/"server.log"),"-o",f"-k {sock} -p 54873 -c listen_addresses=''","-w","start"],stdout=subprocess.DEVNULL,check=True)
    try:
        sql(env,"CREATE ROLE study_reader LOGIN;")
        yield env
    finally:subprocess.run(["pg_ctl","-D",str(db),"-m","fast","-w","stop"],stdout=subprocess.DEVNULL,check=True)

def inspect(env):
    reader=dict(env,PGUSER="study_reader")
    with http_server(reader) as http:
        thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
        try:
            base=f"http://127.0.0.1:{http.server_port}"
            with urlopen(base+"/health",timeout=5) as r:assert json.load(r)["status"]=="ready"
            with urlopen(base+"/api/comparison",timeout=5) as r:value=r.read()
            with urlopen(base+"/api/release",timeout=5) as r:descriptor=r.read()
        finally:http.shutdown();thread.join()
    reject=sql(reader,"BEGIN; DELETE FROM current_publication; ROLLBACK;",check=False)
    assert reject.returncode!=0 and "permission denied" in reject.stderr.lower()
    return value,descriptor

def rehearse(path):
    old=(ROOT/"metropolitan/results/comparison.json").read_bytes()
    new=(ROOT/"results/comparison.json").read_bytes()
    def desc(label,receipt,body):
        return json.dumps(dict(release=label,document_sha256=digest(body),scientific_receipt_sha256=digest(receipt.read_bytes()),
             schema="city-twin.publication/2",api_sha256=digest((ROOT/"publication_db.py").read_bytes()),
             runtime=subprocess.check_output(["postgres","--version"],text=True).strip(),
             deployment="isolated local Unix socket and localhost HTTP; reader role has table SELECT"),sort_keys=True).encode()
    a=desc("metropolitan-v1",ROOT/"metropolitan/results/run-receipt.json",old)
    b=desc("city-twins-r2",ROOT/"results/receipt.json",new)
    with tempfile.TemporaryDirectory(prefix="ct-pg-") as tmp:
        staging=Path(tmp);backup=staging/"snapshot.dump"
        with cluster(staging/"a") as env:
            sql(env,SCHEMA)
            prior=promote(env,old,a);assert inspect(env)==(old,a)
            latest=promote(env,new,b);assert inspect(env)==(new,b)
            assert promote(env,old,a)==prior and inspect(env)==(old,a)
            assert promote(env,new,b)==latest and inspect(env)==(new,b)
            subprocess.run(["pg_dump","-Fc","-f",str(backup),"postgres"],env=env,check=True)
        with cluster(staging/"b") as other:
            start=time.perf_counter()
            subprocess.run(["pg_restore","--exit-on-error","-d","postgres",str(backup)],env=other,check=True)
            seconds=time.perf_counter()-start
            assert inspect(other)==(new,b)
            assert promote(other,old,a)==prior and inspect(other)==(old,a)
        receipt=dict(previous=prior,promoted=latest,document_sha256=digest(new),descriptor=json.loads(b),backup_sha256=digest(backup.read_bytes()),
             pg_restore_seconds_after_new_cluster_started=round(seconds,5),same_physical_host=True,
             checks=["HTTP health, exact document and descriptor bytes","reader SELECT succeeds and DELETE rejected",
                     "promote, rollback, re-promote", "fresh cluster restore and rollback to preserved prior release"])
        path.write_text(json.dumps(receipt,indent=2)+"\n");print(path)
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("receipt",type=Path);rehearse(ap.parse_args().receipt)

