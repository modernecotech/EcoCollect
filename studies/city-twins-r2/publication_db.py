"""Promote, inspect and recover immutable simulation comparison snapshots in PostgreSQL."""
import argparse
import hashlib
import json
import os
import subprocess
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path

SCHEMA="""
CREATE TABLE snapshots (id text PRIMARY KEY, document bytea NOT NULL, descriptor bytea NOT NULL);
CREATE TABLE current_publication (singleton boolean PRIMARY KEY CHECK(singleton), id text NOT NULL REFERENCES snapshots);
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO study_reader;
GRANT SELECT ON snapshots,current_publication TO study_reader;
"""
def sql(env,stmt,check=True):
    return subprocess.run(["psql","-XAtq","-v","ON_ERROR_STOP=1","-d","postgres"],input=stmt,capture_output=True,
                          text=True,env=env,check=check)

def promote(env,document,descriptor):
    # Both operator-supplied byte streams are encoded as hex before being sent to PostgreSQL.
    key=hashlib.sha256(descriptor+b"\0"+document).hexdigest()
    sql(env,f"""BEGIN;
        INSERT INTO snapshots VALUES ('{key}',decode('{document.hex()}','hex'),decode('{descriptor.hex()}','hex'))
        ON CONFLICT (id) DO NOTHING;
        INSERT INTO current_publication VALUES(true,'{key}') ON CONFLICT(singleton) DO UPDATE SET id=EXCLUDED.id;
        COMMIT;""")
    return key

def get(env,field):
    if field not in ("document","descriptor"):raise ValueError("unknown publication field")
    s=sql(env,"SELECT encode("+field+",'hex') FROM snapshots JOIN current_publication USING(id);").stdout.strip()
    if not s:raise LookupError("No active release")
    return bytes.fromhex(s)

def http_server(reader_env,port=0):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            routes={"/api/comparison":"document","/api/release":"descriptor","/health":"descriptor"}
            if self.path not in routes:self.send_error(404);return
            try:body=get(reader_env,routes[self.path])
            except (LookupError,subprocess.SubprocessError):self.send_error(503);return
            if self.path=="/health":body=b'{"status":"ready"}'
            self.send_response(200);self.send_header("Content-Type","application/json; charset=utf-8")
            self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
        def log_message(self,*args):pass
    return ThreadingHTTPServer(("127.0.0.1",port),Handler)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--port",type=int,default=8876)
    args=ap.parse_args()
    with http_server(dict(os.environ,PGUSER="study_reader"),args.port) as server:server.serve_forever()

