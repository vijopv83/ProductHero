"""Local synthetic actual-application reference; not production authentication or hosting."""
import argparse
import base64
import binascii
import hmac
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import json
from pathlib import Path
import secrets
import sqlite3

ROOT=Path(__file__).resolve().parent
SCHEMA="""
CREATE TABLE IF NOT EXISTS request(id INTEGER PRIMARY KEY, owner TEXT NOT NULL,
 amount_minor INTEGER NOT NULL CHECK(amount_minor>0), status TEXT NOT NULL
 CHECK(status IN ('Submitted','Approved','Rejected')), reason TEXT NOT NULL DEFAULT '');
CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, request_id INTEGER NOT NULL REFERENCES request(id),
 actor TEXT NOT NULL, action TEXT NOT NULL, reason TEXT NOT NULL DEFAULT '');
"""
def connect(db):
    conn=sqlite3.connect(db,timeout=5)
    conn.row_factory=sqlite3.Row;conn.execute("PRAGMA foreign_keys=ON");return conn
def initialize(db):
    with connect(db) as c:c.executescript(SCHEMA)
def server(db,credentials,port=0):
    initialize(db)
    # credentials: username -> (role, random local password)
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def response(self,status,payload,kind="application/json"):
            body=payload if isinstance(payload,bytes) else json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type",kind)
            self.send_header("Content-Length",str(len(body)))
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
            if status==401:self.send_header("WWW-Authenticate",'Basic realm="Local synthetic reference"')
            self.end_headers();self.wfile.write(body)
        def actor(self):
            auth=self.headers.get("Authorization","")
            try:
                if not auth.startswith("Basic "):return None
                user,pw=base64.b64decode(auth[6:],validate=True).decode().split(":",1)
                if user in credentials and hmac.compare_digest(pw.encode(),credentials[user][1].encode()):return user,credentials[user][0]
            except (ValueError,UnicodeError,binascii.Error):pass
            return None
        def authorized(self):
            actor=self.actor()
            if not actor:self.response(401,{"error":"Authentication required"})
            return actor
        def do_GET(self):
            actor=self.authorized()
            if not actor:return
            user,role=actor
            if self.path=="/":return self.response(200,(ROOT/"index.html").read_bytes(),"text/html; charset=utf-8")
            if self.path!="/api/requests":return self.response(404,{"error":"Not found"})
            with connect(db) as c:
                if role=="reviewer":rows=c.execute("SELECT * FROM request ORDER BY id").fetchall()
                else:rows=c.execute("SELECT * FROM request WHERE owner=? ORDER BY id",(user,)).fetchall()
            return self.response(200,{"actor":user,"role":role,"requests":[dict(r) for r in rows]})
        def do_POST(self):
            actor=self.authorized()
            if not actor:return
            user,role=actor
            if self.headers.get("Content-Type","").split(";")[0]!="application/json":
                return self.response(415,{"error":"JSON required"})
            # Local same-origin browser requests or explicit non-browser API clients.
            origin=self.headers.get("Origin")
            if origin and origin!="http://"+self.headers.get("Host",""):
                return self.response(403,{"error":"Origin denied"})
            try:
                size=int(self.headers.get("Content-Length","0"))
                if not 0<size<=4096:raise ValueError()
                body=json.loads(self.rfile.read(size))
                if not isinstance(body,dict):raise ValueError()
            except (ValueError,UnicodeError):return self.response(400,{"error":"Invalid body"})
            if self.path=="/api/requests":
                if role!="maker":return self.response(403,{"error":"Maker required"})
                amount=body.get("amount_minor")
                if type(amount) is not int or not 0<amount<=100000000:return self.response(400,{"error":"Invalid amount"})
                with connect(db) as c:
                    cur=c.execute("INSERT INTO request(owner,amount_minor,status) VALUES(?,?,'Submitted')",(user,amount));rid=cur.lastrowid
                    c.execute("INSERT INTO history(request_id,actor,action) VALUES(?,?,'Submitted')",(rid,user))
                return self.response(201,{"id":rid,"status":"Submitted"})
            if self.path!="/api/decision":return self.response(404,{"error":"Not found"})
            if role!="reviewer":return self.response(403,{"error":"Reviewer required"})
            rid=body.get("id");decision=body.get("decision");reason=body.get("reason","")
            if type(rid) is not int or not 0<rid<2**63 or decision not in ("Approved","Rejected") or not isinstance(reason,str) or len(reason)>500 or (decision=="Rejected" and not reason.strip()):
                return self.response(400,{"error":"Invalid decision or reason"})
            with connect(db) as c:
                c.execute("BEGIN IMMEDIATE")
                row=c.execute("SELECT * FROM request WHERE id=?",(rid,)).fetchone()
                if row is None:return self.response(404,{"error":"Not found"})
                if row["owner"]==user:return self.response(403,{"error":"Self review denied"})
                if row["status"]!="Submitted":return self.response(409,{"error":"Already decided"})
                c.execute("UPDATE request SET status=?,reason=? WHERE id=?",(decision,reason,rid))
                c.execute("INSERT INTO history(request_id,actor,action,reason) VALUES(?,?,?,?)",(rid,user,decision,reason))
            return self.response(200,{"id":rid,"status":decision})
    return ThreadingHTTPServer(("127.0.0.1",port),Handler)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db",type=Path,required=True);p.add_argument("--port",type=int,default=8765);a=p.parse_args()
    credentials={u:(r,secrets.token_urlsafe(24)) for u,r in (("maker","maker"),("reviewer","reviewer"))}
    with server(a.db,credentials,a.port) as s:
        print("Local synthetic reference: http://127.0.0.1:"+str(s.server_port),flush=True)
        for u,(_,pw) in credentials.items():print(u+": "+pw,flush=True)
        print("Random session credentials; local HTTP only. Never expose to network.",flush=True)
        s.serve_forever()
if __name__=="__main__":main()
