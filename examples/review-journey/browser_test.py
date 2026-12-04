"""Execute real browser + HTTP + SQLite behavior in the synthetic reference."""
import tempfile,threading
from pathlib import Path
from app import server,connect
from playwright.sync_api import sync_playwright,expect
def main():
    with tempfile.TemporaryDirectory() as tmp:
        db=Path(tmp)/"browser.db"
        with server(db,{"maker":("maker","test-a"),"reviewer":("reviewer","test-b")}) as s:
            thread=threading.Thread(target=s.serve_forever,daemon=True);thread.start()
            try:
                url=f"http://127.0.0.1:{s.server_port}"
                with sync_playwright() as p:
                    b=p.chromium.launch()
                    try:
                        maker=b.new_context(http_credentials={"username":"maker","password":"test-a"});m=maker.new_page();m.goto(url)
                        expect(m.locator("#identity")).to_contain_text("maker");m.locator("#amount").fill("100");m.get_by_role("button",name="Submit").click()
                        expect(m.locator("#rows")).to_contain_text("Submitted")
                        expect(m.get_by_role("button",name="Approve")).to_have_count(0)
                        reviewer=b.new_context(http_credentials={"username":"reviewer","password":"test-b"});r=reviewer.new_page();r.goto(url)
                        expect(r.get_by_role("button",name="Approve")).to_be_visible();r.get_by_role("button",name="Approve").click()
                        expect(r.locator("#rows")).to_contain_text("Approved");m.reload();expect(m.locator("#rows")).to_contain_text("Approved")
                        with connect(db) as c:assert c.execute("SELECT COUNT(*) FROM history").fetchone()[0]==2
                        print("PASS browser maker-to-reviewer approval with real API and persistence")
                    finally:b.close()
            finally:s.shutdown();thread.join()
if __name__=="__main__":main()
