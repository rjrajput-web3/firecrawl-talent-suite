"""Shared extraction helpers: contacts, prices, ratings, weaknesses."""
import re
from urllib.parse import urlparse

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?:\+?\d[\d\s\-()]{7,}\d)")
PRICE_RE = re.compile(r"(₹|Rs\.?|INR|\$|USD|£|€)\s?([\d,]+(?:\.\d{1,2})?)", re.I)
RATING_RE = re.compile(r"(\d(?:\.\d)?)\s*(?:/\s*5|out of 5|stars?|★)", re.I)
REVIEW_COUNT_RE = re.compile(r"([\d,]+)\s+(?:reviews?|ratings?)", re.I)
SOCIAL = {"instagram.com":"Instagram","facebook.com":"Facebook","linkedin.com":"LinkedIn",
          "x.com":"X","twitter.com":"X","youtube.com":"YouTube","wa.me":"WhatsApp"}
JUNK_EMAIL = ("noreply","no-reply","example.","sentry","wixpress",".png",".jpg","@2x")

def clean_emails(text):
    out=[]
    for e in EMAIL_RE.findall(text or ""):
        e=e.lower().strip(".,;()[]<>")
        if any(j in e for j in JUNK_EMAIL): continue
        if e not in out: out.append(e)
    return out

def clean_phones(text):
    out=[]
    for p in PHONE_RE.findall(text or ""):
        digits=re.sub(r"\D","",p)
        if 10 <= len(digits) <= 15 and digits not in [re.sub(r"\D","",x) for x in out]:
            out.append(p.strip())
    return out[:5]

def social_links(text):
    found={}
    for url in re.findall(r"https?://[^\s)\"'<>]+", text or ""):
        host=urlparse(url).netloc.lower().replace("www.","")
        for dom,name in SOCIAL.items():
            if host.endswith(dom): found.setdefault(name,url.rstrip(".,)"))
    return found

def prices(text):
    out=[]
    for cur,amt in PRICE_RE.findall(text or ""):
        try: v=float(amt.replace(",",""))
        except ValueError: continue
        if 10 <= v <= 10000000: out.append({"currency":cur,"amount":v})
    # de-dupe keep order
    seen=set(); uniq=[]
    for p in out:
        k=(p["currency"],p["amount"])
        if k not in seen: seen.add(k); uniq.append(p)
    return uniq

def rating_info(text):
    ratings=[float(x) for x in RATING_RE.findall(text or "") if 0 < float(x) <= 5]
    counts=[int(x.replace(",","")) for x in REVIEW_COUNT_RE.findall(text or "")]
    return {"rating": round(sum(ratings)/len(ratings),2) if ratings else None,
            "review_count": max(counts) if counts else None}

POS=["excellent","great","amazing","best","loved","friendly","fast","quality","recommend"]
NEG=["poor","bad","worst","slow","rude","delay","broken","refund","complaint","dirty"]
def sentiment(text):
    t=(text or "").lower()
    pos=sum(t.count(w) for w in POS); neg=sum(t.count(w) for w in NEG)
    total=pos+neg
    return {"positive_hits":pos,"negative_hits":neg,
            "score": round(pos/total,2) if total else None}

def weaknesses(url, text, emails, socials, rating):
    t=(text or "").lower(); w=[]
    if not url.startswith("https://"): w.append(("No HTTPS","Trust and SEO suffer; browsers warn visitors."))
    if not emails: w.append(("No public business email","Clients cannot reach them easily — lead opportunity."))
    if "contact" not in t: w.append(("No contact section found","Visitors may leave without enquiring."))
    if not any(k in t for k in ["book","order","call now","get a quote","enquire","inquiry","whatsapp"]):
        w.append(("Weak call-to-action","No clear next step for a ready buyer."))
    if rating.get("rating") is None: w.append(("No visible rating/reviews","Social proof missing on the page."))
    elif rating["rating"] < 4.0: w.append(("Low visible rating",f"Rating {rating['rating']}/5 needs attention."))
    if not socials: w.append(("No social links","No Instagram/Facebook/LinkedIn presence linked."))
    if len(t) < 800: w.append(("Thin page content","Very little text — weak for search and trust."))
    if "faq" not in t: w.append(("No FAQ","Common buyer questions unanswered."))
    return [{"issue":a,"why_it_matters":b} for a,b in w]

def lead_score(emails, phones, socials, weak, rating):
    score=40
    score += 20 if emails else 0
    score += 10 if phones else 0
    score += min(10, len(socials)*3)
    score += min(20, len(weak)*4)          # more fixable gaps = better pitch
    if rating.get("rating") and rating["rating"] < 4.2: score += 5
    return max(0,min(100,score))
