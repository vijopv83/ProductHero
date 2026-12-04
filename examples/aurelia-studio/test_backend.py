import base64,json,tempfile,threading,unittest,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from backend import server,connect
class CommerceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/"test.db";self.creds={u:(r,"synthetic-"+u) for u,r in (("customer","customer"),("other","customer"),("staff","staff"))}
        self.s=server(self.db,self.creds,Path(__file__).parent/"mock");self.thread=threading.Thread(target=self.s.serve_forever,daemon=True);self.thread.start()
        self.addCleanup(self.stop)
    def stop(self):self.s.shutdown();self.s.server_close();self.thread.join()
    def call(self,path,user=None,data=None):
        headers={}
        if user:headers["Authorization"]="Basic "+base64.b64encode((user+":"+self.creds[user][1]).encode()).decode()
        if data is not None:headers["Content-Type"]="application/json"
        req=urllib.request.Request(f"http://127.0.0.1:{self.s.server_port}"+path,headers=headers,data=json.dumps(data).encode() if data is not None else None)
        try:
            with urllib.request.urlopen(req,timeout=10) as res:return res.status,json.load(res)
        except urllib.error.HTTPError as e:return e.code,json.load(e)
    def body(self,key="a",sku="AU-P01",qty=1,payment="success"):
        return {"key":key,"lines":[{"sku":sku,"qty":qty}],"delivery":"Synthetic reference","payment":payment}
    def stock(self,sku):
        return next(x["stock"] for x in self.call("/api/state","customer")[1]["catalogue"] if x["sku"]==sku)
    def test_TC001_catalogue(self):
        self.assertEqual(self.call("/api/state")[0],401)
        self.assertEqual(len(self.call("/api/state","customer")[1]["catalogue"]),4)
        self.assertEqual(self.stock("AU-P02"),0)
    def test_TC002_invalid_variants(self):
        self.assertEqual(self.call("/api/checkout","customer",self.body(sku="missing"))[0],400)
        self.assertEqual(self.call("/api/checkout","customer",self.body(sku="AU-P02"))[0],409)
        d=self.body();d["lines"]*=2;self.assertEqual(self.call("/api/checkout","customer",d)[0],400)
    def test_TC003_authoritative_total(self):
        self.assertEqual(self.call("/api/checkout","customer",self.body(qty=0))[0],400)
        d=self.body(sku="AU-E01",qty=2);d["total"]=1
        status,o=self.call("/api/checkout","customer",d)
        self.assertEqual((status,o["total"],self.stock("AU-E01")),(201,400000,1))
    def test_TC004_concurrent_last_unit(self):
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures=[pool.submit(self.call,"/api/checkout",u,self.body(key=u)) for u in ("customer","other")]
            statuses=sorted(f.result()[0] for f in futures)
        self.assertEqual(statuses,[201,409]);self.assertEqual(self.stock("AU-P01"),0)
        self.assertEqual(len(self.call("/api/state","staff")[1]["orders"]),1)
    def test_TC005_failure_replay_and_rollback(self):
        self.assertEqual(self.call("/api/checkout","customer",self.body(payment="failure"))[0],422);self.assertEqual(self.stock("AU-P01"),1)
        d=self.body();d["lines"].append({"sku":"AU-P02","qty":1})
        self.assertEqual(self.call("/api/checkout","customer",d)[0],409);self.assertEqual(self.stock("AU-P01"),1)
        a,o=self.call("/api/checkout","customer",self.body());b,replay=self.call("/api/checkout","customer",self.body())
        self.assertEqual((a,b,o,replay),(201,200,o,o))
        self.assertEqual(self.call("/api/checkout","customer",self.body(sku="AU-E01"))[0],409)
    def test_TC006_fulfilment_and_isolation(self):
        rid=self.call("/api/checkout","customer",self.body())[1]["id"]
        self.assertEqual(self.call("/api/state","other")[1]["orders"],[])
        self.assertEqual(self.call("/api/checkout","staff",self.body())[0],403)
        self.assertEqual(self.call("/api/transition","customer",{"id":rid,"status":"Packed"})[0],403)
        self.assertEqual(self.call("/api/transition","staff",{"id":rid,"status":"Shipped"})[0],409)
        for status in ("Packed","Shipped","Delivered"):
            self.assertEqual(self.call("/api/transition","staff",{"id":rid,"status":status})[0],200)
        with closing(connect(self.db)) as c:
            self.assertEqual(c.execute("SELECT status FROM orders").fetchone()[0],"Delivered")
            self.assertEqual(c.execute("SELECT COUNT(*) FROM history").fetchone()[0],4)
    def test_TC007_simulated_refund(self):
        rid=self.call("/api/checkout","customer",self.body())[1]["id"]
        self.assertEqual(self.call("/api/transition","staff",{"id":rid,"status":"Refunded"})[0],409)
        for status in ("Packed","Shipped","Delivered"):
            self.call("/api/transition","staff",{"id":rid,"status":status})
        self.assertEqual(self.call("/api/transition","customer",{"id":rid,"status":"Refunded"})[0],403)
        self.assertEqual(self.call("/api/transition","staff",{"id":rid,"status":"Refunded"})[0],200)
        self.assertEqual(self.call("/api/transition","staff",{"id":rid,"status":"Refunded"})[0],409)
        self.assertEqual(self.stock("AU-P01"),0)
if __name__=="__main__":unittest.main()
