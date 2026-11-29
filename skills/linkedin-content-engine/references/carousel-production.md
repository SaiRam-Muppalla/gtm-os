# Carousel (document post) production

Load when a post is a document carousel. Pipeline: slide text → HTML slides → render to PDF with `scripts/render-carousel.py` → human views every slide → approval → upload via "add a document".

## 1. Design rules (from the field: a dense 11-page small-type carousel underperformed because of design, not format)
- Size 1080 x 1350 px (4:5 portrait), one slide per page.
- 5-10 slides (default 7). Slide 1 is the hook and the promise; the last slide is one next step. Few words per slide: about 25-40 words maximum; one idea per slide.
- Type: body at least 44 px, headings 72-110 px, high contrast (target contrast ratio 4.5 or more), a legible sans-serif. Test at phone width: if you cannot read it at arm's length, enlarge it.
- Cohesive palette: 1 background, 1 text, 1 accent, 1 neutral; icons and accents match the theme. Same grid and margins (at least 80 px) on every slide. Slide numbers or a progress mark in one fixed place.
- No stock claims, no logos of clients without permission, no invented screenshots or photos. Real photos only with known provenance.
- Add the author name and handle on the last slide only, unless the client's template says otherwise.
- Alt text and a document title (the title shows in the feed): write both.
- The caption restates the promise in one line, adds context, and has no engagement bait.

## 2. Slide text first
Write slide text in `50_assets/linkedin-content-engine__carousel-<n>-slides.md`:
```
S1 hook: <max 10 words>
S2..S(n-1): <heading max 8 words> / <1-2 lines>
Sn next step: <one action>
Caption: <text>   Title: <document title>   Alt: <description>
```
Fact-check slide text exactly like a post (P7).

## 3. HTML template (self-contained)
```html
<!doctype html><meta charset="utf-8">
<style>
  :root { --bg:#0f2b46; --fg:#ffffff; --accent:#f2b84b; --muted:#a9bccf; }
  * { box-sizing: border-box; margin: 0; }
  body { font-family: "Inter", "Helvetica Neue", Arial, sans-serif; }
  .slide { background: var(--bg); color: var(--fg); padding: 100px 90px; display: flex; flex-direction: column; justify-content: center; }
  .slide h1 { font-size: 104px; line-height: 1.08; font-weight: 800; }
  .slide h2 { font-size: 80px; line-height: 1.12; font-weight: 700; color: var(--accent); margin-bottom: 40px; }
  .slide p  { font-size: 54px; line-height: 1.3; }
  .slide .n { position: absolute; bottom: 60px; right: 90px; font-size: 36px; color: var(--muted); }
</style>
<section class="slide"><h1>Slide one hook</h1><span class="n">1 / 7</span></section>
<section class="slide"><h2>Heading</h2><p>One idea, two lines.</p><span class="n">2 / 7</span></section>
```
Use only fonts that exist on the render machine or embed them as base64 `@font-face`.

## 4. Render [CODE]
Install once: `pip install playwright pypdf` then `python3 -m playwright install chromium` (add `--with-deps` on a bare Linux image).
```
python3 skills/linkedin-content-engine/scripts/render-carousel.py slides.html out.pdf --expect 7 --png-dir previews/
```
The script fails (exit 1, no PDF written) on: zero slides, wrong count, content overflowing a slide, wrong page size or page count. Tested 29 Nov 2026 with Playwright 1.63 and pypdf 6.17: 3-slide sample produced 3 pages at 1080 x 1350 px; an overflowing slide was rejected.

## 5. Visual QA (human or vision-capable agent, before approval)
Open each `previews/slide-NN.png`. Check: readable at phone size, no clipped text, contrast, consistent margins, no typos, numbers match the fact-check, slide order tells the story, last slide has one action. Record "viewed N of N slides" in the approval record. Rendering success is not visual approval.

## 6. Upload
1. The file must be available to the browser session. A browser tool cannot read the user's local Downloads folder unless the file is attached to the session or bridged by the runtime. If it cannot, hand the PDF to the user with exact upload steps.
2. In the composer choose the document option ("add a document"), upload the PDF, set the title, paste the approved caption, schedule via the clock icon (the helper script covers text only; do the document steps on screen and verify).
3. After scheduling, verify in the Scheduled tab: caption text, time, and the document attached (title visible). Log in `60_execution/linkedin-content-engine__schedule-log.jsonl`.
4. Limits: PDF/PPT/DOC up to 100 MB and 300 pages (Planable, 2025; re-verify before use).

## 7. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Script exits "overflows" | Too much text or type too large | Cut words first, then reduce size, never below 44 px body. |
| PDF has extra blank pages | Slide taller than 1350 px or margin collapse | Use the script's size lock; remove margins on `.slide`. |
| Fonts differ from preview | Font not installed | Embed fonts or choose a system font. |
| Upload not possible from the agent's browser | File not reachable | Provide the PDF to the user with steps; mark status `drafted`, not `sent`. |
