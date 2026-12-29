import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_data import DEMO_PAGES
from extract import clean_emails, prices, rating_info
from talents import lead_finder, price_scout, review_checker
from report import dashboard_html, leads_csv

class TestSuite(unittest.TestCase):
    def test_emails_filtered(self):
        self.assertEqual(clean_emails("a@b.in noreply@x.com care@brightdental.in"),
                         ["a@b.in","care@brightdental.in"])
    def test_prices(self):
        self.assertEqual([p["amount"] for p in prices("₹799 and ₹1,199")], [799.0,1199.0])
    def test_rating(self):
        r = rating_info("4.8/5 from 1,240 reviews")
        self.assertEqual(r, {"rating":4.8,"review_count":1240})
    def test_lead_finder_weak_business_scores_high(self):
        leads = [lead_finder(p) for p in DEMO_PAGES]
        city = [l for l in leads if "Plumbers" in l["business"]][0]
        self.assertTrue(any("HTTPS" in w["issue"] for w in city["weaknesses"]))
        self.assertGreaterEqual(city["lead_score"], 50)
    def test_price_scout_sorted(self):
        rows = price_scout(DEMO_PAGES)
        amounts = [r["lowest_price"]["amount"] for r in rows]
        self.assertEqual(amounts, sorted(amounts))
        self.assertEqual(rows[0]["gap_vs_cheapest_pct"], 0)
    def test_review_checker(self):
        r = review_checker(DEMO_PAGES[0])
        self.assertEqual(r["verdict"], "Strong proof")
    def test_dashboard_and_csv(self):
        leads = [lead_finder(p) for p in DEMO_PAGES]
        html = dashboard_html(leads, price_scout(DEMO_PAGES),
                              [review_checker(p) for p in DEMO_PAGES])
        self.assertIn("Lead Finder", html); self.assertIn("Bright Dental", html)
        self.assertIn("lead_score", leads_csv(leads))
    def test_empty_page_safe(self):
        l = lead_finder({"url":"https://x.in","title":"X","markdown":""})
        self.assertEqual(l["emails"], []); self.assertTrue(l["weaknesses"])

if __name__ == "__main__":
    unittest.main()
