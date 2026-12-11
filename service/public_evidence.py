"""Load and serve the accepted public Baghdad dossier as a read-only API."""

import argparse
import hashlib
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import sys

import markdown
import psycopg
from psycopg.types.json import Jsonb


ROOT = Path(__file__).resolve().parents[1]


def connect():
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        dbname=os.environ.get("DB_NAME", "ecocollect"),
        user=os.environ["DB_USER"],
        password=Path(os.environ["DB_PASSWORD_FILE"]).read_text(encoding="utf-8").strip(),
        connect_timeout=3,
        options="-c statement_timeout=3000",
    )


def load(dossier):
    subprocess.run(
        [sys.executable, ROOT / "tools/baghdad-dossier.py", "verify", "--reference", dossier],
        check=True,
    )
    bundle_sha256 = hashlib.sha256((dossier / "bundle.json").read_bytes()).hexdigest()
    payload = {
        "schema": "ecocollect.baghdad-public-service.v1",
        "data_class": "public",
        "bundle_sha256": bundle_sha256,
    }
    for name, path in (
        ("municipal_baseline", "municipal-baseline.json"),
        ("geography_release", "geo/geo-release.json"),
        ("civic_work_review", "civic-work-review.json"),
        ("public_case_leads", "public-case-leads.json"),
    ):
        payload[name] = json.loads((dossier / path).read_text(encoding="utf-8"))

    with connect() as connection:
        connection.execute("CREATE SCHEMA IF NOT EXISTS evidence")
        connection.execute("""
            CREATE TABLE IF NOT EXISTS evidence.baghdad_snapshot (
                singleton boolean PRIMARY KEY DEFAULT true CHECK (singleton),
                bundle_sha256 text NOT NULL CHECK (length(bundle_sha256) = 64),
                payload jsonb NOT NULL
            )
        """)
        connection.execute("""
            INSERT INTO evidence.baghdad_snapshot (bundle_sha256, payload)
            VALUES (%s, %s) ON CONFLICT (singleton) DO NOTHING
        """, (bundle_sha256, Jsonb(payload)))
        stored = connection.execute(
            "SELECT bundle_sha256, payload FROM evidence.baghdad_snapshot"
        ).fetchone()
        if stored != (bundle_sha256, payload):
            raise ValueError("the database already holds a different evidence snapshot")


class EvidenceHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/baghdad/twin":
            page = ROOT / "service/baghdad-twin.html"
            if page.is_file():
                self.send_body(HTTPStatus.OK, "text/html; charset=utf-8", page.read_bytes())
            else:
                self.respond(HTTPStatus.SERVICE_UNAVAILABLE, {"status": "twin_dashboard_unbuilt"})
            return
        if self.path not in ("/healthz", "/api/v1/baghdad/evidence", "/baghdad"):
            self.respond(HTTPStatus.NOT_FOUND, {"status": "not_found"})
            return
        try:
            with connect() as connection:
                row = connection.execute(
                    "SELECT bundle_sha256, payload FROM evidence.baghdad_snapshot"
                ).fetchone()
        except (OSError, psycopg.Error):
            row = None
        if row is None:
            self.respond(HTTPStatus.SERVICE_UNAVAILABLE, {"status": "unavailable"})
            return
        bundle_sha256, payload = row
        if self.path == "/baghdad":
            case = (ROOT / "docs/Baghdad_Collection_Case.md").read_text(encoding="utf-8")
            if case.splitlines()[0] != f"<!-- bundle-sha256: {bundle_sha256} -->":
                self.respond(HTTPStatus.SERVICE_UNAVAILABLE, {"status": "case_page_awaiting_review"})
                return
            article = markdown.markdown(case, extensions=["tables"])
            page = (
                '<!doctype html><html lang="en"><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                '<title>Karrada collection case | EcoCollect</title>'
                '<style>body{max-width:54rem;margin:auto;padding:1.2rem;font:1rem/1.6 system-ui}'
                'table{border-collapse:collapse}td,th{padding:.55rem;text-align:left;vertical-align:top;'
                'border-bottom:1px solid #aaa}code{overflow-wrap:anywhere}</style>'
                f'<main>{article}<p><a href="/baghdad/twin">Explore the simulated service year</a></p><p><a href="/api/v1/baghdad/evidence">View the public data</a></p></main></html>'
            )
            self.send_body(HTTPStatus.OK, "text/html; charset=utf-8", page.encode("utf-8"))
            return
        if self.path == "/healthz":
            payload = {"status": "ready", "bundle_sha256": bundle_sha256}
        self.respond(HTTPStatus.OK, payload)

    def respond(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.send_body(status, "application/json", body)

    def send_body(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    loader = commands.add_parser("load")
    loader.add_argument("dossier", type=Path)
    server = commands.add_parser("serve")
    server.add_argument("--host", default="127.0.0.1")
    server.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    if "DB_USER" not in os.environ or "DB_PASSWORD_FILE" not in os.environ:
        parser.error("set DB_USER and DB_PASSWORD_FILE for the database identity")
    if args.command == "load":
        load(args.dossier.resolve(strict=True))
    else:
        with ThreadingHTTPServer((args.host, args.port), EvidenceHandler) as http:
            http.serve_forever()


if __name__ == "__main__":
    main()
