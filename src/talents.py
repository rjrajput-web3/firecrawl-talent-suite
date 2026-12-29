"""Three talents in one suite: Lead Finder, Price Scout, Review Checker."""
from extract import (clean_emails, clean_phones, social_links, prices,
                     rating_info, sentiment, weaknesses, lead_score)

def lead_finder(page):
    text = page["markdown"]
    emails, phones, socials = clean_emails(text), clean_phones(text), social_links(text)
    rating = rating_info(text)
    weak = weaknesses(page["url"], text, emails, socials, rating)
    return {
        "business": page["title"], "url": page["url"],
        "emails": emails, "phones": phones, "socials": socials,
        "rating": rating, "weaknesses": weak,
        "lead_score": lead_score(emails, phones, socials, weak, rating),
        "pitch_angle": (weak[0]["issue"] if weak else "Already strong — sell growth, not fixes"),
    }

def price_scout(pages):
    rows = []
    for p in pages:
        ps = prices(p["markdown"])
        if ps:
            best = min(ps, key=lambda x: x["amount"])
            rows.append({"business": p["title"], "url": p["url"],
                         "lowest_price": best, "all_prices": ps})
    rows.sort(key=lambda r: r["lowest_price"]["amount"])
    if rows:
        base = rows[0]["lowest_price"]["amount"]
        for r in rows:
            r["gap_vs_cheapest_pct"] = round((r["lowest_price"]["amount"]/base - 1) * 100, 1) if base else 0
    return rows

def review_checker(page):
    text = page["markdown"]
    r, s = rating_info(text), sentiment(text)
    verdict = "No review proof on page"
    if r["rating"] is not None:
        verdict = "Strong proof" if r["rating"] >= 4.5 else "Decent proof" if r["rating"] >= 4.0 else "Weak proof — fix first"
    return {"business": page["title"], "url": page["url"], **r,
            "sentiment": s, "verdict": verdict}
