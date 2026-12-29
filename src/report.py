"""Premium HTML dashboard + CSV/JSON export. Zero dependencies."""
import csv, html, io, json

def esc(x): return html.escape(str(x))

def dashboard_html(leads, prices_rows, reviews):
    cards = "".join(
        f'<div class="card"><h3>{esc(l["business"])}</h3>'
        f'<div class="score">{l["lead_score"]}<span>/100 lead score</span></div>'
        f'<p>📧 {esc(", ".join(l["emails"]) or "—")}<br>📞 {esc(", ".join(l["phones"]) or "—")}</p>'
        f'<p>⭐ {esc(l["rating"]["rating"] or "—")} ({esc(l["rating"]["review_count"] or 0)} reviews)</p>'
        f'<p class="pitch">Pitch: {esc(l["pitch_angle"])}</p>'
        + "".join(f'<span class="tag">{esc(w["issue"])}</span>' for w in l["weaknesses"][:5])
        + "</div>" for l in leads)
    price_rows = "".join(
        f'<tr><td>{esc(r["business"])}</td><td>{esc(r["lowest_price"]["currency"])}{r["lowest_price"]["amount"]:,.0f}</td>'
        f'<td>+{r.get("gap_vs_cheapest_pct",0)}%</td></tr>' for r in prices_rows)
    review_rows = "".join(
        f'<tr><td>{esc(r["business"])}</td><td>{esc(r["rating"] or "—")}</td>'
        f'<td>{esc(r["review_count"] or 0)}</td><td>{esc(r["verdict"])}</td></tr>' for r in reviews)
    best = max(leads, key=lambda x: x["lead_score"]) if leads else None
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Firecrawl Talent Suite</title>
<style>body{{font-family:system-ui;background:#0b1020;color:#e8ecf8;margin:0;padding:32px}}
h1{{font-size:34px}} .sub{{color:#9aa7c7}} .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}}
.card{{background:#151c33;border:1px solid #26325c;border-radius:16px;padding:18px}}
.score{{font-size:40px;font-weight:800;color:#ffb347}} .score span{{font-size:13px;color:#9aa7c7}}
.tag{{display:inline-block;background:#26325c;border-radius:20px;padding:3px 10px;margin:3px;font-size:12px}}
.pitch{{color:#7ee2a8}} table{{width:100%;border-collapse:collapse;background:#151c33;border-radius:12px;overflow:hidden}}
td,th{{padding:10px 14px;border-bottom:1px solid #26325c;text-align:left}} h2{{margin-top:36px}}</style></head>
<body><h1>🔥 Firecrawl Talent Suite</h1>
<p class="sub">Lead Finder · Price Scout · Review Checker — one scrape, three talents.
Best lead: <b>{esc(best["business"]) if best else "—"}</b> ({best["lead_score"] if best else 0}/100)</p>
<h2>🎯 Client Leads</h2><div class="grid">{cards}</div>
<h2>💰 Price Scout</h2><table><tr><th>Business</th><th>Lowest price</th><th>Gap vs cheapest</th></tr>{price_rows}</table>
<h2>⭐ Review Checker</h2><table><tr><th>Business</th><th>Rating</th><th>Reviews</th><th>Verdict</th></tr>{review_rows}</table>
</body></html>"""

def leads_csv(leads):
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["business","url","emails","phones","rating","reviews","lead_score","pitch_angle","weaknesses"])
    for l in leads:
        w.writerow([l["business"],l["url"],";".join(l["emails"]),";".join(l["phones"]),
                    l["rating"]["rating"],l["rating"]["review_count"],l["lead_score"],
                    l["pitch_angle"],"; ".join(x["issue"] for x in l["weaknesses"])])
    return buf.getvalue()

def summary_json(leads, prices_rows, reviews):
    return json.dumps({"leads":leads,"prices":prices_rows,"reviews":reviews}, indent=2, ensure_ascii=False)
