"""Actual browser journeys for the original enterprise lab."""
import os
from pathlib import Path
import unittest
from playwright.sync_api import sync_playwright, expect

class EnterpriseTests(unittest.TestCase):
    def setUp(self):
        self.p=sync_playwright().start()
        self.addCleanup(self.p.stop)
        self.b=self.p.chromium.launch()
        self.addCleanup(self.b.close)
        self.page=self.b.new_page(viewport={"width":1280,"height":900})
        self.errors=[]
        self.page.on("pageerror",lambda e:self.errors.append(str(e)))
        self.page.goto(os.environ.get("PH_ENTERPRISE_URL",(Path(__file__).resolve().parents[1]/"site/enterprise.html").as_uri()))
        if os.environ.get("PH_EXPECT_LIBRARY"):
            expect(self.page.locator("html")).to_have_attribute("data-library",os.environ["PH_EXPECT_LIBRARY"])
    def tearDown(self):
        self.assertEqual([],self.errors)
    def test_grid_selection_and_filter(self):
        p=self.page
        p.get_by_label("Select REQ-001",exact=True).check()
        p.get_by_role("button",name="Next",exact=True).click()
        p.get_by_label("Select REQ-005",exact=True).check()
        p.get_by_label("Filter requests").select_option("Approved")
        expect(p.locator("#grid [role=status]")).to_contain_text("4 records")
        p.get_by_role("button",name="Use selected").click()
        expect(p.locator("#bulk-result")).to_have_text("Selected: REQ-001, REQ-005")
        p.get_by_label("Search requests").fill("not present")
        expect(p.get_by_text("No matching records")).to_be_visible()
        p.get_by_label("Search requests").fill("")
        p.get_by_role("button",name="Amount",exact=True).click()
        expect(p.locator("#grid th[aria-sort]")).to_have_text("Amount")
        p.get_by_text("Columns",exact=True).click()
        p.locator("#grid details").get_by_label("Amount",exact=True).uncheck()
        expect(p.locator("#grid thead")).not_to_contain_text("Amount")
        p.get_by_role("button",name="Clear selection").click()
        expect(p.get_by_role("button",name="Use selected")).to_be_disabled()
    def test_conditional_form_and_theme(self):
        p=self.page;form=p.locator("#form")
        form.get_by_role("button",name="Validate and submit").click()
        expect(form.locator("[aria-invalid=true]")).to_have_count(2)
        form.get_by_label("Reference").fill("REQ-X")
        form.get_by_label("Decision").select_option("Return")
        expect(form.get_by_label("Return reason")).to_be_visible()
        form.get_by_role("button",name="Validate and submit").click()
        expect(form.get_by_label("Return reason")).to_be_focused()
        form.get_by_label("Return reason").fill("Review needed")
        for theme in ("mono","dark","light"):
            p.locator("#theme").select_option(theme)
            expect(form.get_by_label("Return reason")).to_have_value("Review needed")
        form.get_by_role("button",name="Validate and submit").click()
        expect(p.locator("#form-output")).to_contain_text("Review needed")
        form.get_by_label("Decision").select_option("Approve")
        expect(form.get_by_label("Return reason")).not_to_be_visible()
        form.get_by_role("button",name="Validate and submit").click()
        expect(p.locator("#form-output")).not_to_contain_text("reason")
        p.click("#reset-form")
        expect(form.get_by_label("Reference")).to_have_value("")
    def test_exact_decimal_and_choice(self):
        p=self.page;f=p.locator("#finance")
        f.get_by_label("Amount (USD)").fill("10.01")
        f.get_by_label("Percentage").fill("100.01")
        f.get_by_role("button",name="Validate and submit").click()
        expect(f.get_by_text("Percentage: Above maximum")).to_be_visible()
        f.get_by_label("Percentage").fill("12.34")
        f.get_by_role("button",name="Validate and submit").click()
        expect(p.locator("#finance-output")).to_have_text("Amount minor units: 1001\nPercentage basis points: 1234")
        p.get_by_label("Branch",exact=True).select_option("B02")
        p.get_by_label("Search Branch").fill("South")
        expect(p.get_by_label("Branch",exact=True)).to_have_value("B02")
        expect(p.locator("#choice-result")).to_have_text("Selected branch: B02")
    def test_shell_and_narrow_layout(self):
        p=self.page
        p.get_by_role("link",name="Dynamic form").click()
        expect(p.locator("#crumb")).to_have_text("Dynamic form")
        p.click("#nav-toggle")
        expect(p.locator("#lab-nav")).not_to_be_visible()
        p.click("#nav-toggle")
        p.set_viewport_size({"width":360,"height":800})
        self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"),360)

if __name__=="__main__": unittest.main()
