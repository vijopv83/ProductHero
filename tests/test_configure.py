"""Questionnaire and prompt formatting tests; no subprocess or agent required."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import configure

class ConfigureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packs = configure.load_catalog()

    def run_answers(self, answers):
        it = iter(answers)
        return configure.configure(self.packs,ask=lambda _:next(it),show=lambda _:None)

    def test_mixed_parent_and_dedup(self):
        c = self.run_answers(["Branch camera","1","DOM-04","","BFSI-03,BFSI-03","BIZ-07,BIZ-16","","warm-hospitality","Gold custody"])
        self.assertEqual(["DOM-04","DOM-01","BFSI-03","BIZ-07","BIZ-16"],c["selection"]["selected_ids"])
        self.assertIn("BFSI (DOM-01)",configure.format_prompt(c,self.packs))
        self.assertIn("Colour palette: warm-hospitality",configure.format_prompt(c,self.packs))
    def test_no_unselected_packs(self):
        c = self.run_answers(["Learning","","8","","","BIZ-13","","",""])
        self.assertEqual(["DOM-08","BIZ-13"],c["selection"]["selected_ids"])
    def test_custom_brand_reference(self):
        c=self.run_answers(["Brand","1","DOM-05","","","","","custom","brand.json",""])
        self.assertIn("Approved brand reference: brand.json",configure.format_prompt(c,self.packs))
    def test_new_domain_questionnaire(self):
        c=self.run_answers(["Security desk","1","DOM-17","DOM-24","","BIZ-16","","","Synthetic incidents"])
        self.assertEqual(["DOM-17","DOM-24","BIZ-16"],c["selection"]["selected_ids"])
        self.assertIn("Cybersecurity (DOM-17)",configure.format_prompt(c,self.packs))
    def test_invalid_choice_reprompts(self):
        values = iter(["999","DOM-03"])
        self.assertEqual("DOM-03",configure.choose("Domain",[("DOM-03","Hedge Funds")],ask=lambda _:next(values),show=lambda _:None))
    def test_extended_preferences(self):
        prefs=configure.design_preferences(ask=lambda _:"",show=lambda _:None)
        self.assertEqual("WCAG 2.2 AA",prefs["accessibility"])
        self.assertEqual("automatic",prefs["density"])
        self.assertEqual(len(configure.DESIGN_PREFERENCES),len(prefs))
    def test_new_task_routing_and_modes(self):
        for task,phrase in [(4,"project-management delivery mode"),(5,"actual application implementation prompt"),(6,"design artifacts and preview only"),(7,"Research and validate the idea")]:
            c=self.run_answers(["Synthetic",str(task),"DOM-05","","","","","","Scope"])
            p=configure.format_prompt(c,self.packs)
            self.assertIn(phrase,p);self.assertNotIn("Build the actual interactive static HTML",p)
        self.assertTrue(set(configure.DELIVERY_MODES)<=set(configure.DESIGN_PREFERENCES["delivery"]))
    def test_review_never_builds(self):
        c = self.run_answers(["Review","3","3","","","","","","Audit screens"])
        p = configure.format_prompt(c,self.packs)
        self.assertIn("Do not edit source",p)
        self.assertNotIn("Build the actual interactive static HTML",p)

if __name__=="__main__":
    unittest.main()
