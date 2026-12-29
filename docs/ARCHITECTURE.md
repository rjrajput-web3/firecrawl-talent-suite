# Architecture

- `suite.py` — CLI entry point (`--demo` or live URLs)
- `src/firecrawl_client.py` — official Firecrawl scrape API, key from env only
- `src/extract.py` — emails, phones, socials, prices, ratings, sentiment, weaknesses, lead score
- `src/talents.py` — Lead Finder, Price Scout, Review Checker
- `src/report.py` — premium HTML dashboard, CSV, JSON (zero dependencies)
- `src/demo_data.py` — offline demo businesses
- `tests/test_suite.py` — 8 unit tests

Design rule: one scrape feeds all three talents, so credits are never wasted
re-fetching the same page.
