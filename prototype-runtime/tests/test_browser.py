"""Run against a scaffolded local HTTP server. Real Chromium is required."""
import os
import unittest
from playwright.sync_api import sync_playwright

class PrototypeBrowserTests(unittest.TestCase):
    def setUp(self):
        self.p=sync_playwright().start()
        self.addCleanup(self.p.stop)
        self.browser=self.p.chromium.launch()
        self.addCleanup(self.browser.close)
        self.page=self.browser.new_page(viewport={"width":1280,"height":900})
        self.errors=[]
        self.page.on("pageerror",lambda e:self.errors.append(str(e)))
        self.page.goto(os.environ.get("PH_TEST_URL","http://127.0.0.1:8000"))
        mode=os.environ.get("PH_EXPECT_LIBRARY")
        if mode:
            self.assertEqual(mode,self.page.locator("html").get_attribute("data-library"))
    def test_workflow_theme_reset(self):
        p=self.page
        p.get_by_role("button",name="Open REQ-001").click()
        self.assertTrue(p.locator("#approve").is_disabled())
        p.click("#submit")
        self.assertEqual("Submitted",p.locator("#detail-state").inner_text())
        p.select_option("#role","checker")
        p.click("#return")
        self.assertIn("reason",p.locator("#feedback").inner_text())
        p.fill("#reason","Synthetic correction")
        p.click("#return")
        self.assertEqual("Returned",p.locator("#detail-state").inner_text())
        p.select_option("#palette","financial-confidence")
        self.assertEqual("financial-confidence",p.locator("html").get_attribute("data-palette"))
        p.select_option("#theme","mono")
        self.assertEqual("Returned",p.locator("#detail-state").inner_text())
        p.select_option("#theme","dark")
        p.reload()
        self.assertEqual("financial-confidence",p.locator("html").get_attribute("data-palette"))
        self.assertEqual("dark",p.locator("html").get_attribute("data-theme"))
        p.get_by_role("button",name="Open REQ-001").click()
        self.assertEqual("Returned",p.locator("#detail-state").inner_text())
        p.click("#reset")
        p.locator("#confirm button[value=reset]").click()
        p.get_by_role("button",name="Open REQ-001").click()
        self.assertEqual("Draft",p.locator("#detail-state").inner_text())
        self.assertEqual([],self.errors)
    def test_table_and_keyboard_tabs(self):
        p=self.page
        p.get_by_role("button",name="Next",exact=True).click()
        self.assertTrue(p.get_by_role("button",name="Open REQ-003").is_visible())
        p.get_by_role("searchbox").fill("no such item")
        self.assertTrue(p.get_by_text("No matching records").is_visible())
        p.locator("#tab-decision").focus();p.keyboard.press("ArrowRight")
        self.assertEqual("true",p.locator("#tab-context").get_attribute("aria-selected"))
        self.assertTrue(p.locator("#context-panel").is_visible())
        p.set_viewport_size({"width":360,"height":800})
        self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"),360)
        self.assertEqual([],self.errors)

if __name__=="__main__":
    unittest.main()
