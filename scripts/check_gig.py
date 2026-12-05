"""Check a Fiverr gig draft against platform limits.

gig.json: {"title": "I will ...", "tags": ["..."], "description": "...",
           "faq": [{"q": "...", "a": "..."}], "packages": [{"name": "Basic", "price": 50, "days": 3}, ...]}
"""
import json
import sys


def check(g):
    out = []
    t = g.get("title", "")
    if not t.lower().startswith("i will"):
        out.append("title should start with 'I will'")
    if len(t) > 80:
        out.append(f"title {len(t)}/80 chars")
    tags = g.get("tags", [])
    if len(tags) != 5:
        out.append(f"{len(tags)} tags (Fiverr allows up to 5; use all 5)")
    for tag in tags:
        if len(tag) > 20:
            out.append(f"tag '{tag}' is {len(tag)} chars; keep tags short (about 20 or fewer)")
    d = g.get("description", "")
    if len(d) > 1200:
        out.append(f"description {len(d)}/1200 chars")
    if len(d) < 400:
        out.append(f"description only {len(d)} chars; buyers want detail (aim 700-1200)")
    faq = g.get("faq", [])
    if len(faq) < 4:
        out.append(f"{len(faq)} FAQs (aim 4-6)")
    pk = g.get("packages", [])
    if len(pk) == 3:
        prices = [p.get("price", 0) for p in pk]
        if prices != sorted(prices):
            out.append("package prices should rise Basic < Standard < Premium")
    elif pk:
        out.append(f"{len(pk)} packages (3 converts better: Basic/Standard/Premium)")
    return out


if __name__ == "__main__":
    problems = check(json.load(open(sys.argv[1], encoding="utf-8")))
    print("OK - gig fits Fiverr's limits" if not problems else "\n".join("- " + p for p in problems))
    sys.exit(1 if problems else 0)
