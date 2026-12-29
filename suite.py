#!/usr/bin/env python3
"""Firecrawl Talent Suite — Lead Finder + Price Scout + Review Checker.

Usage:
  python3 suite.py --demo
  FIRECRAWL_API_KEY=... python3 suite.py https://business1.com https://business2.com
Outputs: examples/dashboard.html, examples/leads.csv, examples/summary.json
"""
import argparse, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from demo_data import DEMO_PAGES
from firecrawl_client import scrape
from talents import lead_finder, price_scout, review_checker
from report import dashboard_html, leads_csv, summary_json

def run(pages, outdir="examples"):
    leads = sorted((lead_finder(p) for p in pages), key=lambda x: -x["lead_score"])
    prices_rows, reviews = price_scout(pages), [review_checker(p) for p in pages]
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir,"dashboard.html"),"w").write(dashboard_html(leads, prices_rows, reviews))
    open(os.path.join(outdir,"leads.csv"),"w").write(leads_csv(leads))
    open(os.path.join(outdir,"summary.json"),"w").write(summary_json(leads, prices_rows, reviews))
    for l in leads:
        print(f'{l["lead_score"]:>3}/100  {l["business"]}  emails={l["emails"]}  pitch={l["pitch_angle"]}')
    print(f"\nDashboard: {outdir}/dashboard.html")
    return leads, prices_rows, reviews

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("urls", nargs="*")
    ap.add_argument("--demo", action="store_true"); a = ap.parse_args()
    pages = DEMO_PAGES if a.demo or not a.urls else [scrape(u) for u in a.urls]
    run(pages)
