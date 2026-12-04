"""Actual browser-to-API flow against local SQLite, with desktop/mobile evidence."""
import argparse,tempfile,threading,json
from pathlib import Path
from contextlib import closing
from backend import server,connect
from playwright.sync_api import sync_playwright,expect
def run(site,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        db=Path(tmp)/"aurelia.sqlite"
        with server(db,{"customer":("customer","test-a"),"staff":("staff","test-b")},site) as s:
            thread=threading.Thread(target=s.serve_forever,daemon=True);thread.start()
            try:
                url=f"http://127.0.0.1:{s.server_port}"
                with sync_playwright() as p:
                    browser=p.chromium.launch()
                    try:
                        c=browser.new_context(viewport={"width":1280,"height":900},http_credentials={"username":"customer","password":"test-a"})
                        page=c.new_page();errors=[];page.on("pageerror",lambda e:errors.append(str(e)));page.goto(url)
                        expect(page.locator("#customer")).to_be_visible();expect(page.locator("#role-label")).to_be_hidden()
                        page.screenshot(path=str(out/"storefront.png"),full_page=True)
                        page.locator("#add-AU-E01").click();expect(page.locator("#total")).to_have_text("₹2,000.00")
                        page.locator("#checkout").click();expect(page.locator("#message")).to_have_text("Order #1 confirmed")
                        expect(page.locator("#my-orders")).to_contain_text("Confirmed")
                        staff=browser.new_context(http_credentials={"username":"staff","password":"test-b"},viewport={"width":1280,"height":900})
                        reviewer=staff.new_page();reviewer.on("pageerror",lambda e:errors.append(str(e)));reviewer.goto(url)
                        expect(reviewer.locator("#staff")).to_be_visible();expect(reviewer.locator("#customer")).to_be_hidden()
                        reviewer.screenshot(path=str(out/"staff.png"),full_page=True)
                        for state in ("Packed","Shipped","Delivered","Refunded"):
                            reviewer.locator("#order-1-"+state).click();expect(reviewer.locator("#staff-orders")).to_contain_text(state)
                        page.reload();expect(page.locator("#my-orders")).to_contain_text("Refunded")
                        mobile=browser.new_context(viewport={"width":360,"height":800},http_credentials={"username":"customer","password":"test-a"});m=mobile.new_page();m.on("pageerror",lambda e:errors.append(str(e)));m.goto(url);expect(m.locator("#customer")).to_be_visible();assert m.evaluate("document.documentElement.scrollWidth<=innerWidth")
                        m.screenshot(path=str(out/"mobile.png"),full_page=True)
                        assert not errors,errors
                        with closing(connect(db)) as con:
                            assert con.execute("SELECT COUNT(*) FROM history").fetchone()[0]==5
                            assert con.execute("SELECT qty FROM stock WHERE sku='AU-E01'").fetchone()[0]==2
                        print("PASS actual Chromium customer/staff/order/history/mobile flow")
                    finally:browser.close()
            finally:s.shutdown();thread.join()
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("site",type=Path);a.add_argument("out",type=Path);args=a.parse_args();run(args.site,args.out)
