"""Firecrawl scrape client (official API). Key only from environment."""
import json, os, urllib.request

API = "https://api.firecrawl.dev/v1/scrape"

def scrape(url, api_key=None, timeout=60):
    key = api_key or os.environ.get("FIRECRAWL_API_KEY")
    if not key:
        raise RuntimeError("FIRECRAWL_API_KEY not set — use --demo or export your key")
    body = json.dumps({"url": url, "formats": ["markdown"]}).encode()
    req = urllib.request.Request(API, data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode())
    md = (data.get("data") or {}).get("markdown") or ""
    meta = (data.get("data") or {}).get("metadata") or {}
    return {"url": url, "title": meta.get("title") or url, "markdown": md}
