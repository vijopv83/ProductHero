"""Browser smoke checks; execute with approved Python Playwright + Chromium."""
from pathlib import Path
import unittest
import os
from playwright.sync_api import sync_playwright, expect

URL = (Path(__file__).resolve().parents[1] / "site/index.html").as_uri()

class WorkbenchTests(unittest.TestCase):
    def setUp(self):
        self.p = sync_playwright().start()
        self.browser = self.p.chromium.launch()
        self.page = self.browser.new_page(viewport={"width": 1280, "height": 900})
        self.errors=[]
        self.page.on('pageerror',lambda e:self.errors.append(str(e)))
        self.page.goto(os.environ.get('PH_WORKBENCH_URL',URL))
        mode=os.environ.get('PH_EXPECT_LIBRARY')
        if mode:
            expect(self.page.locator('html')).to_have_attribute('data-library',mode)
    def tearDown(self):
        self.browser.close()
        self.p.stop()
        self.assertEqual([],self.errors)
    def test_theme_preserves_state_and_filter(self):
        self.page.fill("#search", "REQ-001")
        self.page.select_option("#theme", "mono")
        self.assertEqual("mono", self.page.locator("html").get_attribute("data-theme"))
        self.assertEqual(1, self.page.locator("#queue tr:visible").count())
        self.page.select_option("#theme", "dark")
        self.assertEqual("REQ-001", self.page.input_value("#search"))
        self.page.fill("#search","no match")
        self.assertTrue(self.page.locator("#empty").is_visible())
    def test_maker_checker_and_reset(self):
        self.assertTrue(self.page.locator("#approve-audit").is_disabled())
        self.page.click("#submit-audit")
        self.assertEqual("Submitted", self.page.locator("#audit-state").inner_text())
        self.assertTrue(self.page.locator("#approve-audit").is_disabled())
        self.page.select_option("#role","checker")
        self.page.click("#return-audit")
        self.assertIn("reason",self.page.locator("#audit-result").inner_text())
        self.page.fill("#reason","Check evidence")
        self.page.click("#return-audit")
        self.assertEqual("Returned", self.page.locator("#audit-state").inner_text())
        self.page.select_option("#role","maker")
        self.page.click("#submit-audit")
        self.page.select_option("#role","checker")
        self.page.click("#approve-audit")
        self.assertEqual("Approved", self.page.locator("#audit-state").inner_text())
        self.page.click("#reset")
        self.assertEqual("Draft",self.page.locator("#audit-state").inner_text())
    def test_dialog_and_incident(self):
        self.page.fill("[name=reference]","REQ-009")
        self.page.fill("[name=description]","Test draft")
        self.page.click("#example-form button")
        self.page.locator("#confirm button[value=confirm]").click()
        self.assertIn("REQ-009",self.page.locator("#form-result").inner_text())
        self.page.click("#ack")
        self.assertIn("note",self.page.locator("#event-result").inner_text())
        self.page.fill("#event-note","Illustrative review")
        self.page.click("#dismiss")
        self.assertEqual("False positive",self.page.locator("#event-state").inner_text())
    def test_narrow_viewport(self):
        self.page.set_viewport_size({"width":360,"height":800})
        self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"),360)

if __name__ == "__main__":
    unittest.main()
