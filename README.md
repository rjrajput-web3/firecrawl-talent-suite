# 🔥 Firecrawl Talent Suite

**One scrape. Three talents. A full client-hunting report.**

Point it at business websites and it turns each page — scraped clean with
[Firecrawl](https://firecrawl.dev) — into actionable intelligence:

| Talent | What it does |
|---|---|
| 🎯 **Lead Finder** | Public business email, phone, socials, weaknesses, lead score /100, and a ready pitch angle |
| 💰 **Price Scout** | Every price on the page, cheapest first, gap % vs the cheapest competitor |
| ⭐ **Review Checker** | Rating, review count, sentiment signals, and a plain-English verdict |

Output: a premium dark **HTML dashboard**, a **CSV** lead sheet for outreach,
and **JSON** for your own tools. Zero dependencies — pure Python 3.

## Quick start

```bash
# See it instantly, no API key needed:
python3 suite.py --demo
open examples/dashboard.html

# Real businesses (Firecrawl credits):
export FIRECRAWL_API_KEY=your_key_here
python3 suite.py https://business1.com https://business2.com
```

## Example output

```
 80/100  FitPro Gym           emails=['join@fitpro.in']  pitch=Thin page content
 65/100  City Plumbers        emails=[]  pitch=No HTTPS
```

The weakest website often scores highest — its gaps *are* your pitch:
no HTTPS, no public email, no reviews, no call-to-action.

## How it works

```
URLs ──► Firecrawl scrape (clean Markdown)
            ├── Lead Finder    → contacts + weaknesses + score
            ├── Price Scout    → prices + competitor gap
            └── Review Checker → rating + sentiment + verdict
                        └──► dashboard.html · leads.csv · summary.json
```

## Tests

```bash
python3 -m unittest discover tests -v   # 8 tests
```

## Responsible use

Only public business contact details are extracted. Respect each site's
terms and robots rules, don't spam, and pitch help — not pressure.
API keys are read from the environment only; never commit them.

## Docs

- [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md)

MIT License.
