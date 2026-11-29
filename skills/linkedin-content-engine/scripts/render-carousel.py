#!/usr/bin/env python3
"""render-carousel.py - render an HTML slides file to a 1080x1350 multi-page PDF for a LinkedIn document post.

INSTALL (once)
    pip install playwright pypdf
    python3 -m playwright install chromium
  (Linux without system libraries: python3 -m playwright install --with-deps chromium)

USAGE
    python3 render-carousel.py slides.html out.pdf [--png-dir previews/] [--expect N] [--size 1080x1350]

INPUT CONTRACT
    The HTML file is self-contained (inline CSS, data: URIs or local relative assets, fonts embedded or system fonts).
    Each slide is one element matching  .slide  (default selector; override with --selector).
    The script forces every slide to exactly WxH px, one slide per PDF page, backgrounds printed, zero margins.

CHECKS (the script exits non-zero and prints the reason; it never writes a PDF it knows is wrong)
    - at least one slide found; count equals --expect when given
    - no slide content overflows its box (scrollWidth/scrollHeight greater than the box by more than 2 px)
    - PDF page count equals slide count and every page is WxH px (1 px = 0.75 pt)
    - with --png-dir, one PNG per slide is written so a human can look at each slide before approval

NOTES
    LinkedIn accepts PDF, PPT(X), DOC(X) up to 100 MB and 300 pages (third-party source, 2025; re-verify before use).
    Use large type and few words per slide; see references/carousel-production.md.
"""
import argparse
import sys
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is not installed. Run: pip install playwright pypdf && python3 -m playwright install chromium")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--selector", default=".slide")
    ap.add_argument("--size", default="1080x1350", help="WxH in px (default 1080x1350, 4:5 portrait)")
    ap.add_argument("--expect", type=int, default=None, help="expected slide count")
    ap.add_argument("--png-dir", default=None, help="also write slide-01.png ... for visual review")
    a = ap.parse_args()

    w, h = (int(x) for x in a.size.lower().split("x"))
    src = Path(a.html).resolve()
    if not src.is_file():
        sys.exit(f"input not found: {src}")
    out = Path(a.pdf).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    css = f"""
      @page {{ size: {w}px {h}px; margin: 0; }}
      html, body {{ margin: 0 !important; padding: 0 !important; background: #fff; }}
      {a.selector} {{ box-sizing: border-box !important; width: {w}px !important; height: {h}px !important;
        overflow: hidden !important; page-break-after: always; break-after: page; position: relative; }}
      {a.selector}:last-of-type {{ page-break-after: auto; break-after: auto; }}
    """
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": w, "height": h})
        page.goto(src.as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts && document.fonts.ready")
        page.add_style_tag(content=css)
        slides = page.query_selector_all(a.selector)
        n = len(slides)
        if n == 0:
            sys.exit(f"no elements match {a.selector}")
        if a.expect is not None and n != a.expect:
            sys.exit(f"found {n} slides, expected {a.expect}")
        # overflow check on the slide and on every descendant that sticks out of the slide box
        bad = page.evaluate(
            """(sel) => [...document.querySelectorAll(sel)].map((s, i) => {
                 const r = s.getBoundingClientRect();
                 const out = [...s.querySelectorAll('*')].some(e => { const b = e.getBoundingClientRect();
                   return b.width > 0 && (b.right > r.right + 2 || b.bottom > r.bottom + 2 || b.left < r.left - 2 || b.top < r.top - 2); });
                 return (s.scrollWidth > s.clientWidth + 2 || s.scrollHeight > s.clientHeight + 2 || out) ? i + 1 : null;
               }).filter(Boolean)""",
            a.selector,
        )
        if bad:
            sys.exit(f"content overflows the slide box on slide(s) {bad}: shorten text or reduce type size; no PDF written")
        if a.png_dir:
            d = Path(a.png_dir)
            d.mkdir(parents=True, exist_ok=True)
            for i, s in enumerate(slides, 1):
                s.screenshot(path=str(d / f"slide-{i:02d}.png"))
        page.pdf(path=str(out), width=f"{w}px", height=f"{h}px", print_background=True,
                 margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, prefer_css_page_size=True)
        browser.close()

    try:
        from pypdf import PdfReader
    except ImportError:
        print(f"wrote {out} ({n} slides). pypdf missing, page check skipped: pip install pypdf")
        return
    r = PdfReader(str(out))
    if len(r.pages) != n:
        out.unlink(missing_ok=True)
        sys.exit(f"PDF has {len(r.pages)} pages for {n} slides; PDF removed. Check for content spilling past a slide.")
    for i, pg in enumerate(r.pages, 1):
        pw, ph = float(pg.mediabox.width) / 0.75, float(pg.mediabox.height) / 0.75
        if abs(pw - w) > 2 or abs(ph - h) > 2:
            out.unlink(missing_ok=True)
            sys.exit(f"page {i} is {pw:.0f}x{ph:.0f}px, expected {w}x{h}; PDF removed")
    print(f"OK: {out} - {n} pages at {w}x{h}px, {out.stat().st_size/1024:.0f} KB")


if __name__ == "__main__":
    main()
