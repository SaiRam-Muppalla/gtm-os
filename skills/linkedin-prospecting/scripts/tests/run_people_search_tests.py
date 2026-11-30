#!/usr/bin/env python3
"""Headless-Chromium test for ../people-search-extract.js using a synthetic, fictional DOM.
Run: python3 run_people_search_tests.py   (needs: pip install playwright; python3 -m playwright install chromium)
The page is served through Playwright request interception under a linkedin.com people-search URL, so no real network call is made.
Cases: (1) good fixture with 10 cards incl. mutual-connection and follows-you links -> ok:true with exact rows;
(2) negative control: the same script with the mention filter disabled must NOT pass (shows the fix matters);
(3-8) broken DOMs and wrong pages must return ok:false (fail safe)."""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).parent
script = (here.parent / "people-search-extract.js").read_text()
fixture = (here / "people-search-fixture.html").read_text()
expected = json.loads((here / "people-search-expected.json").read_text())
URL = "https://www.linkedin.com/search/results/people/?keywords=test"
fails = []

def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" :: " + detail if detail and not cond else ""))
    if not cond: fails.append(name)

def run(browser, html, js=script, url=URL):
    ctx = browser.new_context(viewport={"width": 1200, "height": 2000})
    page = ctx.new_page()
    page.route("**/*", lambda r: r.fulfill(status=200, content_type="text/html", body=html))
    page.goto(url)
    res = page.evaluate(js)
    ctx.close()
    return res

with sync_playwright() as pw:
    b = pw.chromium.launch()
    # 1. good fixture
    r = run(b, fixture)
    check("1a ok:true on fixture", r["ok"] is True, str(r.get("error")))
    check("1b 10 rows (>= 8 cards)", r["count"] == 10 == len(expected), f"count={r['count']}")
    rows = {x["slug"]: x for x in r["rows"]}
    for e in expected:
        x = rows.get(e["slug"])
        good = bool(x) and all(x[k] == e[k] for k in ("degree", "button", "name", "headline", "location"))
        check("1c row " + e["slug"], good, json.dumps(x))
    check("1d no mutual-only slug became a row", "illustrative-kofi-asante" not in rows and "illustrative-ravi-menon" not in rows)
    check("1e Follow card has connectInMore", rows["illustrative-dara-oyelaran"]["connectInMore"] is True)
    check("1f evidence includes card text only", "Ben Castillo" not in rows["illustrative-ava-lindqvist"]["evidence"] and "Northfield" in rows["illustrative-ava-lindqvist"]["evidence"])
    # 2. negative control
    broken_js = script.replace("links.filter((a) => !isMention(a))", "links.filter(() => true)")
    assert broken_js != script
    rc = run(b, fixture, broken_js)
    ok_rows = rc["ok"] and rc["count"] == 10 and all(rows.get(x["slug"]) and x["name"] == rows[x["slug"]]["name"] for x in rc["rows"])
    check("2 negative control (mention filter off) does NOT reproduce the correct output", not ok_rows, f"ok={rc['ok']} count={rc['count']}")
    # 3. no degree markers anywhere
    nodeg = re.sub(r"&bull; (1st|2nd|3rd\+)", "", fixture)
    r = run(b, nodeg)
    check("3 no degree markers -> ok:false", r["ok"] is False and r["count"] == 0, str(r.get("error")))
    # 4. no profile links
    r = run(b, re.sub(r'href="[^"]*/in/[^"]*"', 'href="#"', fixture))
    check("4 no /in/ links -> ok:false", r["ok"] is False and "no profile links" in (r["error"] or ""), str(r.get("error")))
    # 5. only mutual links (every result link stripped)
    only = re.sub(r'<a href="[^"]*/in/[^"]*"><img[^>]*></a>', "", fixture)
    only = re.sub(r'<div class="title"><a href="[^"]*">(<span>[^<]*</span>)</a>', r'<div class="title">\1', only)
    r = run(b, only)
    check("5 only mention links -> ok:false", r["ok"] is False, str(r.get("error")))
    # 6. degraded markup: no headline text and no buttons
    degraded = re.sub(r'<div class="head">[^<]*</div>', "", fixture)
    degraded = re.sub(r'<div class="actions">.*?</div></div></li>', '<div class="actions"></div></div></li>', degraded)
    r = run(b, degraded)
    check("6 degraded selectors -> ok:false", r["ok"] is False and "degraded" in (r["error"] or ""), str(r.get("error")))
    # 7/8 wrong page and login wall
    r = run(b, fixture, url="https://www.linkedin.com/feed/")
    check("7 not a people search page -> ok:false", r["ok"] is False and "not a people search" in (r["error"] or ""), str(r.get("error")))
    r = run(b, fixture, url="https://www.linkedin.com/checkpoint/challenge/?x=1")
    check("8 checkpoint -> ok:false", r["ok"] is False and "login wall" in (r["error"] or ""), str(r.get("error")))
    b.close()

print("RESULT:", "FAIL (" + ", ".join(fails) + ")" if fails else "ALL PASS")
sys.exit(1 if fails else 0)
