import base64,json,tempfile,threading,unittest,urllib.request,urllib.error
from pathlib import Path
from app import server,connect
class Integration(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.db=Path(self.temp.name)/"test.db"
        self.credentials={"maker":("maker","local-test-a"),"other":("maker","local-test-b"),"reviewer":("reviewer","local-test-c")}
        self.s=server(self.db,self.credentials)
        self.t=threading.Thread(target=self.s.serve_forever,daemon=True);self.t.start()
        self.addCleanup(self.close)
    def close(self):self.s.shutdown();self.s.server_close();self.t.join()
    def call(self,path,user=None,data=None):
        headers={}
        if user:headers["Authorization"]="Basic "+base64.b64encode((user+":"+self.credentials[user][1]).encode()).decode()
        if data is not None:headers["Content-Type"]="application/json"
        req=urllib.request.Request("http://127.0.0.1:"+str(self.s.server_port)+path,headers=headers,data=json.dumps(data).encode() if data is not None else None)
        try:
            with urllib.request.urlopen(req,timeout=5) as res:return res.status,json.load(res)
        except urllib.error.HTTPError as e:return e.code,json.load(e)
    def test_requirements_and_negative_access(self):
        self.assertEqual(self.call("/api/requests")[0],401)
        self.assertEqual(self.call("/api/requests","reviewer",{"amount_minor":100})[0],403)
        self.assertEqual(self.call("/api/requests","maker",{"amount_minor":0})[0],400)
        status,row=self.call("/api/requests","maker",{"amount_minor":100})
        self.assertEqual(status,201);rid=row["id"]
        self.assertEqual(self.call("/api/requests","other")[1]["requests"],[])
        self.assertEqual(self.call("/api/decision","maker",{"id":rid,"decision":"Approved"})[0],403)
        self.assertEqual(self.call("/api/decision","reviewer",{"id":rid,"decision":"Rejected"})[0],400)
        self.assertEqual(self.call("/api/decision","reviewer",{"id":rid,"decision":"Approved"})[0],200)
        self.assertEqual(self.call("/api/decision","reviewer",{"id":rid,"decision":"Approved"})[0],409)
        self.assertEqual(self.call("/api/requests","maker")[1]["requests"][0]["status"],"Approved")
        with connect(self.db) as c:self.assertEqual(c.execute("SELECT action FROM history ORDER BY id").fetchall()[1][0],"Approved")
    def test_persistence_and_rejection(self):
        rid=self.call("/api/requests","maker",{"amount_minor":125})[1]["id"]
        self.assertEqual(self.call("/api/decision","reviewer",{"id":rid,"decision":"Rejected","reason":"Missing evidence"})[0],200)
        with connect(self.db) as c:self.assertEqual(tuple(c.execute("SELECT status,reason FROM request").fetchone()),("Rejected","Missing evidence"))
if __name__=="__main__":unittest.main()
