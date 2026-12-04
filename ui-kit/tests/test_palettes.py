"""Check real CSS token resolution across all 30 gallery variants, not WCAG certification."""
import json
import os
from pathlib import Path
import unittest
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
class PaletteBrowserTests(unittest.TestCase):
    def test_all_variants(self):
        catalogue=json.loads((ROOT/"palettes/catalog.json").read_text())["palettes"]
        with sync_playwright() as p:
            browser=p.chromium.launch()
            self.addCleanup(browser.close)
            page=browser.new_page()
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.goto(os.environ.get("PH_PALETTE_URL",(ROOT/"site/palettes.html").as_uri()))
            for preset in catalogue:
                page.select_option("#palette",preset["id"])
                for theme in ("light","mono","dark"):
                    with self.subTest(palette=preset["id"],theme=theme):
                        page.select_option("#theme",theme)
                        self.assertEqual(preset["id"],page.locator("html").get_attribute("data-palette"))
                        self.assertEqual(theme,page.locator("html").get_attribute("data-theme"))
                        tokens=page.evaluate("""() => {
                          const s=getComputedStyle(document.documentElement),v={};
                          for(const key of ['base-100','base-200','base-300','base-content','primary','primary-content','secondary','secondary-content','accent','accent-content','neutral','neutral-content','info','info-content','success','success-content','warning','warning-content','error','error-content'])v[key]=s.getPropertyValue('--color-'+key).trim();
                          for(const key of ['muted','line','focus'])v[key]=s.getPropertyValue('--ph-'+key).trim();
                          return v;
                        }""")
                        def luminance(h):
                            self.assertRegex(h,r"^#[0-9a-fA-F]{6}$")
                            rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
                            if theme=="mono": self.assertEqual(1,len(set(rgb)))
                            return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),rgb))
                        def pair(f,b,m):
                            x,y=sorted((luminance(tokens[f]),luminance(tokens[b])))
                            self.assertGreaterEqual((y+.05)/(x+.05),m,(f,b))
                        roles=("primary","secondary","accent","neutral","info","success","warning","error")
                        for bg in ("base-100","base-200","base-300"):
                            for fg in ("base-content","muted",*roles): pair(fg,bg,4.5)
                            for fg in ("line","focus"): pair(fg,bg,3)
                        for role in roles: pair(role+"-content",role,4.5)
                        self.assertEqual(8,page.locator(".palette-swatch").count())
            page.click("#action")
            self.assertIn("completed",page.locator("#feedback").inner_text())
            self.assertEqual([],errors)
if __name__=="__main__": unittest.main()
