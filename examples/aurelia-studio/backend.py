"""Local synthetic commerce reference. No real payments, shipping or production identity."""
import argparse,base64,binascii,hmac,json,secrets,sqlite3
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from contextlib import closing
ROOT=Path(__file__).resolve().parent
CATALOGUE=json.loads((ROOT/"mock/assets/catalogue.js").read_text().split("=",1)[1].strip().removesuffix(";"))
NEXT={"Confirmed":"Packed","Packed":"Shipped","Shipped":"Delivered","Delivered":"Refunded"}
SCHEMA="""
CREATE TABLE IF NOT EXISTS stock(sku TEXT PRIMARY KEY, qty INTEGER NOT NULL CHECK(qty>=0));
CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, attempt TEXT NOT NULL, payload TEXT NOT NULL, total INTEGER NOT NULL CHECK(total>0), lines TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('Confirmed','Packed','Shipped','Delivered','Refunded')), UNIQUE(owner,attempt));
CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id), actor TEXT NOT NULL, status TEXT NOT NULL);
"""
def connect(db):
    c=sqlite3.connect(db,timeout=10);c.row_factory=sqlite3.Row;c.execute("PRAGMA foreign_keys=ON");return c
def initialize(db):
    with closing(connect(db)) as c,c:
        c.executescript(SCHEMA)
        c.executemany("INSERT OR IGNORE INTO stock VALUES(?,?)",[(p["sku"],p["stock"]) for p in CATALOGUE])
def order(r):return {"id":r["id"],"status":r["status"],"total":r["total"],"lines":json.loads(r["lines"])}
class DomainError(Exception):
    def __init__(self,status,message):self.status=status;super().__init__(message)
def check(condition,status,message):
    if not condition:raise DomainError(status,message)
def get_state(db,user,role):
    with closing(connect(db)) as c:
        qty=dict(c.execute("SELECT sku,qty FROM stock").fetchall())
        rows=c.execute("SELECT * FROM orders ORDER BY id" if role=="staff" else "SELECT * FROM orders WHERE owner=? ORDER BY id",() if role=="staff" else (user,)).fetchall()
    return {"role":role,"catalogue":[{**p,"stock":qty[p["sku"]]} for p in CATALOGUE],"orders":[order(r) for r in rows]}
def checkout(db,user,role,body):
    check(role=="customer",403,"Customer required")
    key=body.get("key");lines=body.get("lines");delivery=body.get("delivery");payment=body.get("payment")
    check(isinstance(key,str) and 1<=len(key)<=100 and isinstance(delivery,str) and 0<len(delivery.strip())<=80 and len(delivery)<=80 and payment in ("success","failure") and isinstance(lines,list) and 1<=len(lines)<=len(CATALOGUE),400,"Invalid checkout")
    prices={p["sku"]:p["price"] for p in CATALOGUE};seen=set();canonical=[]
    for l in lines:
        check(isinstance(l,dict) and isinstance(l.get("sku"),str) and l["sku"] in prices and l["sku"] not in seen and type(l.get("qty")) is int and 1<=l["qty"]<=100,400,"Invalid SKU or quantity")
        seen.add(l["sku"]);canonical.append({"sku":l["sku"],"qty":l["qty"]})
    canonical.sort(key=lambda l:l["sku"])
    # Delivery reference is synthetic, not an address record. Exclude it from persisted request payload.
    payload=json.dumps({"lines":canonical,"payment":payment},sort_keys=True)
    with closing(connect(db)) as c,c:
        c.execute("BEGIN IMMEDIATE")
        previous=c.execute("SELECT * FROM orders WHERE owner=? AND attempt=?",(user,key)).fetchone()
        if previous:
            check(previous["payload"]==payload,409,"Attempt key already used for different items or outcome")
            return order(previous),200
        check(payment=="success",422,"Simulated payment failed")
        total=sum(prices[l["sku"]]*l["qty"] for l in canonical)
        for l in canonical:
            changed=c.execute("UPDATE stock SET qty=qty-? WHERE sku=? AND qty>=?",(l["qty"],l["sku"],l["qty"]))
            check(changed.rowcount==1,409,"Stock unavailable")
        rid=c.execute("INSERT INTO orders(owner,attempt,payload,total,lines,status) VALUES(?,?,?,?,?,'Confirmed')",(user,key,payload,total,json.dumps(canonical))).lastrowid
        c.execute("INSERT INTO history(order_id,actor,status) VALUES(?,?,'Confirmed')",(rid,user))
        return order(c.execute("SELECT * FROM orders WHERE id=?",(rid,)).fetchone()),201
def transition(db,user,role,body):
    check(role=="staff",403,"Staff required")
    rid=body.get("id");status=body.get("status")
    check(type(rid) is int and 0<rid<2**63 and isinstance(status,str),400,"Invalid transition")
    with closing(connect(db)) as c,c:
        c.execute("BEGIN IMMEDIATE")
        row=c.execute("SELECT * FROM orders WHERE id=?",(rid,)).fetchone()
        check(row is not None,404,"Order not found")
        check(NEXT.get(row["status"])==status,409,"Invalid transition")
        c.execute("UPDATE orders SET status=? WHERE id=?",(status,rid))
        c.execute("INSERT INTO history(order_id,actor,status) VALUES(?,?,?)",(rid,user,status))
        return order(c.execute("SELECT * FROM orders WHERE id=?",(rid,)).fetchone())
def server(db,credentials,site,port=0):
    site=Path(site);initialize(db)
    # Explicit allowlist; never serve the database or arbitrary paths.
    assets={"/":("index.html","text/html; charset=utf-8"),"/assets/daisyui.css":("assets/daisyui.css","text/css"),"/assets/store.css":("assets/store.css","text/css"),"/assets/catalogue.js":("assets/catalogue.js","application/javascript"),"/assets/app.js":("assets/app.js","application/javascript")}
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def respond(self,status,data,kind="application/json"):
            body=data if isinstance(data,bytes) else json.dumps(data).encode()
            self.send_response(status);self.send_header("Content-Type",kind);self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
            if status==401:self.send_header("WWW-Authenticate",'Basic realm="Local Aurelia reference"')
            self.end_headers();self.wfile.write(body)
        def actor(self):
            try:
                value=self.headers.get("Authorization","")
                if not value.startswith("Basic "):return None
                u,p=base64.b64decode(value[6:],validate=True).decode().split(":",1)
                if u in credentials and hmac.compare_digest(p.encode(),credentials[u][1].encode()):return u,credentials[u][0]
            except (ValueError,UnicodeError,binascii.Error):pass
            return None
        def authenticate(self):
            a=self.actor()
            if not a:self.respond(401,{"error":"Authentication required"})
            return a
        def do_GET(self):
            a=self.authenticate()
            if not a:return
            if self.path=="/api/state":return self.respond(200,get_state(db,*a))
            if self.path=="/assets/adapter.js":return self.respond(200,(ROOT/"backend-adapter.js").read_bytes(),"application/javascript")
            if self.path in assets:
                path,mime=assets[self.path]
                if (site/path).is_file():return self.respond(200,(site/path).read_bytes(),mime)
            self.respond(404,{"error":"Not found"})
        def do_POST(self):
            a=self.authenticate()
            if not a:return
            try:
                check(self.headers.get("Content-Type","").split(";")[0]=="application/json",415,"JSON required")
                origin=self.headers.get("Origin")
                check(not origin or origin=="http://"+self.headers.get("Host",""),403,"Origin denied")
                size=int(self.headers.get("Content-Length","0"))
                check(0<size<=8192,400,"Invalid body size")
                body=json.loads(self.rfile.read(size))
                check(isinstance(body,dict),400,"Invalid body")
                if self.path=="/api/checkout":
                    result,status=checkout(db,*a,body);return self.respond(status,result)
                if self.path=="/api/transition":return self.respond(200,transition(db,*a,body))
                return self.respond(404,{"error":"Not found"})
            except DomainError as e:self.respond(e.status,{"error":str(e)})
            except (ValueError,UnicodeError):self.respond(400,{"error":"Invalid JSON"})
            except sqlite3.Error:self.respond(503,{"error":"Local database unavailable"})
    return ThreadingHTTPServer(("127.0.0.1",port),Handler)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db",type=Path,required=True);p.add_argument("--site",type=Path,required=True);p.add_argument("--port",type=int,default=8766);a=p.parse_args()
    if not (a.site/"assets/daisyui.css").is_file():p.error("Compile mock first and supply generated modular directory")
    creds={u:(r,secrets.token_urlsafe(24)) for u,r in (("customer","customer"),("other","customer"),("staff","staff"))}
    with server(a.db,creds,a.site,a.port) as s:
        print(f"Local synthetic store http://127.0.0.1:{s.server_port}",flush=True)
        for u,(_,pw) in creds.items():print(u+": "+pw,flush=True)
        print("Local HTTP only; no real transactions; never expose to network.",flush=True);s.serve_forever()
if __name__=="__main__":main()
