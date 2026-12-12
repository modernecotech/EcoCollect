"""Exercise isolation using synthetic case rows before and after restoring a private local cluster."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from recover import cluster
from publication_db import sql

def roles(env):
    sql(env,"CREATE ROLE baghdad_operator LOGIN; CREATE ROLE kisumu_operator LOGIN;")
def validate(env):
    for city in ("baghdad","kisumu"):
        user=city+"_operator"
        e=dict(env,PGUSER=user)
        assert sql(e,"SELECT case_id FROM cases ORDER BY case_id;").stdout.strip()==city+"-example"
        opposite="kisumu" if city=="baghdad" else "baghdad"
        assert sql(e,"SELECT count(*) FROM cases WHERE case_id='"+opposite+"-example';").stdout.strip()=="0"
        assert sql(e,"UPDATE cases SET amount=0;",check=False).returncode!=0
    assert sql(dict(env,PGUSER="study_reader"),"SELECT * FROM cases;",check=False).returncode!=0
with tempfile.TemporaryDirectory(prefix="twin-roles-") as tmp:
    d=Path(tmp);dump=d/"samples.pg"
    with cluster(d/"first") as e:
        roles(e)
        sql(e,"""CREATE TABLE cases (case_id text PRIMARY KEY, tenant_role text NOT NULL, amount integer);
        INSERT INTO cases VALUES ('baghdad-example','baghdad_operator',100),('kisumu-example','kisumu_operator',200);
        ALTER TABLE cases ENABLE ROW LEVEL SECURITY; ALTER TABLE cases FORCE ROW LEVEL SECURITY;
        CREATE POLICY read_owned ON cases FOR SELECT USING (tenant_role=current_user);
        GRANT SELECT ON cases TO baghdad_operator,kisumu_operator;""")
        validate(e);subprocess.run(["pg_dump","-Fc","-f",str(dump),"postgres"],env=e,check=True)
    with cluster(d/"restored") as e:
        roles(e);subprocess.run(["pg_restore","--exit-on-error","-d","postgres",str(dump)],env=e,check=True);validate(e)
    (ROOT/"tenant-check.json").write_text(json.dumps(dict(type="local synthetic database exercise",stage=["original","fresh local restore"],
         validated=["each of two named read roles sees only its own case","other city filter returns no rows",
                    "operators lack update permission","public evidence reader cannot read the tenant table"],
         boundary="No real restricted data. Private socket, same physical workstation. Identity federation, production policies and independent-site continuity require separate testing."),indent=2)+"\n")
    print("PostgreSQL tenant read scope and permissions passed before and after restoration.")

