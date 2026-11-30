/**
 * linkedin-scheduler-helpers.js
 * Schedules and extracts the account owner's OWN LinkedIn posts through LinkedIn's free native scheduler.
 * Tested 21 Nov 2026 (desktop Chrome, linkedin.com/feed). Re-test after any LinkedIn UI change.
 *
 * HOW TO RUN [BROWSER]
 *   1. Signed-in browser, account owner's session, on https://www.linkedin.com/feed/ .
 *   2. Paste this whole file into the DevTools console (or inject with the browser tool's JavaScript executor).
 *   3. It defines window.LI. Nothing runs until you call a function.
 *   4. Call ONE job first, verify it on screen, then queue the rest.
 *
 * API (all async unless noted; all throw Error on any mismatch, never guess)
 *   LI.fill(text)                   Opens the composer if needed, writes `text` verbatim. "\n" = new paragraph, "\n\n" = blank line.
 *                                   Retries up to 3 times; throws 'composer text does not match' if the editor text differs after.
 *   LI.clock()            (sync)    Returns the schedule (clock) icon element beside the Post button, or null.
 *   LI.setWhen(date, time, expect)  date 'mm/dd/yyyy'; time exactly as listed by LinkedIn, e.g. '3:30 PM';
 *                                   expect = the 'Posting at ...' text LinkedIn must show, e.g. 'Wed, Nov 25, 3:30 PM'.
 *                                   Throws 'LinkedIn did not accept <date> <time>' after 4 tries.
 *   LI.dropCard()                   Dismisses the link preview card so the post reads as text with a clickable link. Returns true/false.
 *   LI.schedule(job)                job = { text, date, time, expect, day? }. Fill -> set date/time -> Confirm -> drop card ->
 *                                   re-check text -> Schedule -> wait for 'Post scheduled'. Returns { posting, dropped }.
 *   LI.queue(jobs)                  Runs jobs strictly one after another with a 3.5 s gap. STOPS at the first failure.
 *                                   Results (ok/error per job) are returned and stored in LI.results.
 *   LI.extractScheduled()           Opens the 'Scheduled (n)' tab and returns [{ when, chars, links, sig, body }] for every scheduled post.
 *                                   sig = first 16 hex chars of SHA-256 over the body with all whitespace removed.
 *   LI.compare(approvedText, extractedBody, urlMap)
 *                                   Pure helper (sync-safe, no page access besides crypto for `sig`; returns a Promise). Replaces every
 *                                   https://lnkd.in/... link in extractedBody with the approved URL from urlMap (an object { lnkdUrl: approvedUrl }
 *                                   or an array of approved URLs in order of appearance), then strips the URLs from both texts and compares them
 *                                   whitespace-normalised. Returns { match, urlsMatch, approvedNorm, bodyNorm, sig }.
 *                                   `match` needs the text AND the URL lists to be equal; a lnkd.in link that is not in urlMap fails `urlsMatch`.
 *   LI.sha256(string)               Full SHA-256 hex.   LI.textOf(editorEl) / LI.editor()   Composer helpers.
 *
 * VERIFY AFTER SCHEDULING (hash check)
 *   Preferred: LI.compare(approvedText, row.body, urlMap) for each post (see above).
 *   Legacy check: for each approved post compute sig = (await LI.sha256(approvedText.replace(/\s+/g,''))).slice(0,16)
 *   and compare with the extracted row for the same time. Differences in `links` are expected only where LinkedIn rewrote
 *   URLs to https://lnkd.in/... ; compare the rest. Any mismatch: stop, report, fix by hand with approval.
 *
 * FAILURE BEHAVIOUR
 *   Every step checks the page state and throws a named error ('"Start a post" not found', 'composer did not load',
 *   'schedule panel did not open', 'LinkedIn did not accept ...', 'composer did not come back with a Schedule button',
 *   'text changed before scheduling', 'no "Post scheduled" confirmation', 'Scheduled tab not found').
 *   queue() records the error and halts, leaving later jobs untouched. After any error: take a screenshot, check the Scheduled
 *   tab for a partial or duplicate post BEFORE retrying, and never click through an unexpected dialog (a Premium upsell,
 *   a CAPTCHA, a login wall or a rate-limit page means stop and report).
 *   Selectors are tied to LinkedIn's current markup (TipTap/ProseMirror editor, data-testid="time-picker-input"); if they break,
 *   fall back to manual scheduling on screen and log the selector failure.
 *
 * GUARDRAILS
 *   Own account, own posts, the free native scheduler only. Run only text and times a human approved in this engagement.
 *   Low volume: one post at a time, seconds apart. Automating LinkedIn at scale is against its terms of service.
 *   No CAPTCHA, authwall or rate-limit bypass. If the schedule panel shows any Premium label or payment prompt, stop.
 *
 * EXAMPLE
 *   await LI.schedule({ day: 1, text: "First line\nSecond line", date: "12/02/2026", time: "3:30 PM", expect: "Wed, Dec 2, 3:30 PM" });
 *   const rows = await LI.extractScheduled(); console.table(rows.map(({ body, ...r }) => r));
 */

window.LI = (() => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const vis = el => !!(el && el.getClientRects().length);
  async function waitFor(fn, t = 15000, step = 250) {
    const t0 = Date.now();
    while (Date.now() - t0 < t) { let v = null; try { v = fn(); } catch (e) {} if (v) return v; await wait(step); }
    return null;
  }
  const editor = () => document.querySelector('.ProseMirror[contenteditable="true"]');
  const textOf = ed => [...ed.querySelectorAll('p')].map(p => p.innerText.replace(/\n$/, '')).join('\n');
  const btnText = re => [...document.querySelectorAll('button')].filter(vis).find(b => re.test(b.innerText.trim()));
  const postingText = () => (document.body.innerText.match(/Posting at ([^\n]+)/) || [])[1] || null;
  const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;

  async function sha256(s) {
    const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
    return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
  }

  // 1. Open the composer and fill it with exact text. Each "\n" is a new paragraph, so "\n\n" leaves a blank line.
  async function fill(text) {
    let ed = editor();
    if (!ed) {
      const start = [...document.querySelectorAll('button,div[role=button]')].find(e => /^Start a post$/.test(e.innerText.trim()));
      if (!start) throw new Error('"Start a post" not found: open linkedin.com/feed first');
      start.click();
      ed = await waitFor(editor, 45000, 300);
      if (!ed) throw new Error('composer did not load');
      await wait(2500); // the composer re-renders once after loading
    }
    const nodes = text.split('\n').map(l => (l ? { type: 'paragraph', content: [{ type: 'text', text: l }] } : { type: 'paragraph' }));
    let got = '';
    for (let k = 0; k < 3 && got !== text; k++) {
      ed = editor();
      if (!ed || !ed.editor) { await wait(1000); continue; }
      if (textOf(ed).trim() && textOf(ed) !== text) ed.editor.commands.clearContent(true);
      if (textOf(ed) !== text) ed.editor.chain().focus().insertContent(nodes).run();
      await wait(1200);
      got = textOf(editor());
    }
    if (got !== text) throw new Error('composer text does not match');
    return true;
  }

  // 2. The clock icon is an <a> beside the Post button.
  function clock() {
    const post = btnText(/^(Post|Schedule)$/);
    let c = post;
    for (let i = 0; i < 6 && c; i++) { c = c.parentElement; const a = c && [...c.querySelectorAll('a')].find(x => vis(x)); if (a) return a; }
    return null;
  }

  // 3. Date as mm/dd/yyyy, time exactly as LinkedIn lists it ("3:30 PM"); expect = "Wed, Nov 25, 3:30 PM".
  async function setWhen(date, time, expect) {
    for (let k = 0; k < 4; k++) {
      const dateIn = [...document.querySelectorAll('input')].filter(vis).find(i => /\d{1,2}\/\d{1,2}\/\d{4}/.test(i.value));
      const timeIn = document.querySelector('[data-testid="time-picker-input"]');
      if (!dateIn || !timeIn) throw new Error('schedule panel inputs not found');
      dateIn.focus(); setter.call(dateIn, date);
      ['input', 'change'].forEach(t => dateIn.dispatchEvent(new Event(t, { bubbles: true })));
      dateIn.dispatchEvent(new FocusEvent('blur', { bubbles: true }));
      await wait(400);
      timeIn.click(); timeIn.focus(); setter.call(timeIn, time);
      timeIn.dispatchEvent(new Event('input', { bubbles: true }));
      const item = await waitFor(() => {
        const menu = document.getElementById(timeIn.getAttribute('aria-controls'));
        return menu && [...menu.querySelectorAll('[role=menuitemradio]')].find(e => e.textContent.trim() === time);
      }, 5000, 200);
      if (item) { item.click(); await wait(700); }
      const p = postingText();
      const confirm = btnText(/^Confirm$/);
      if (p && p.includes(expect) && confirm && !confirm.disabled) return p;
      await wait(800);
    }
    throw new Error('LinkedIn did not accept ' + date + ' ' + time);
  }

  // 4. Drop the link preview card (the URL stays clickable in the text).
  async function dropCard() {
    await waitFor(() => !document.body.innerText.includes('Loading preview'), 10000);
    await wait(400);
    const card = document.querySelector('img[src*="articleshare"]');
    if (!card) return false;
    let c = card;
    for (let i = 0; i < 10 && c; i++) { c = c.parentElement; const b = c && c.querySelector('button[aria-label="Dismiss"]'); if (b) { b.click(); await wait(500); return true; } }
    return false;
  }

  // Full run for one post: { text, date: '11/25/2026', time: '3:30 PM', expect: 'Wed, Nov 25, 3:30 PM' }
  async function schedule(job) {
    await fill(job.text);
    await wait(1500);
    const k = clock(); if (!k) throw new Error('clock icon not found');
    k.click();
    if (!(await waitFor(() => document.querySelector('[data-testid="time-picker-input"]'), 20000))) throw new Error('schedule panel did not open');
    await wait(800);
    await setWhen(job.date, job.time, job.expect);
    btnText(/^Confirm$/).click();
    let s = await waitFor(() => btnText(/^Schedule$/), 6000);
    if (!s && btnText(/^Confirm$/)) { btnText(/^Confirm$/).click(); s = await waitFor(() => btnText(/^Schedule$/), 12000); }
    if (!s) throw new Error('composer did not come back with a Schedule button');
    const dropped = await dropCard();
    if (textOf(editor()) !== job.text) throw new Error('text changed before scheduling');
    const posting = postingText();
    btnText(/^Schedule$/).click();
    const ok = await waitFor(() => !editor() && /Post scheduled/.test(document.body.innerText), 15000);
    if (!ok) throw new Error('no "Post scheduled" confirmation');
    return { posting, dropped };
  }

  // Run a list of jobs one after another; results land in LI.results.
  async function queue(jobs) {
    const results = (LI.results = []);
    for (const job of jobs) {
      try { results.push({ day: job.day, ...(await schedule(job)), ok: true }); }
      catch (e) { results.push({ day: job.day, ok: false, error: String(e.message || e) }); break; }
      await wait(3500);
    }
    return results;
  }

  // Extract every scheduled post (time + full text) from the composer's "Scheduled (n)" tab.
  async function extractScheduled() {
    if (!editor()) {
      const start = [...document.querySelectorAll('button,div[role=button]')].find(e => /^Start a post$/.test(e.innerText.trim()));
      start.click(); await waitFor(editor, 45000, 300); await wait(2500);
    }
    clock().click();
    const tab = await waitFor(() => [...document.querySelectorAll('button,a,[role=tab]')].find(e => /^Scheduled \(\d+\)$/.test(e.innerText.trim())), 15000);
    if (!tab) throw new Error('Scheduled tab not found');
    tab.click();
    await waitFor(() => [...document.querySelectorAll('*')].some(e => e.children.length === 0 && /^Posting (Mon|Tue|Wed|Thu|Fri|Sat|Sun), /.test(e.textContent.trim())), 20000);
    await wait(1500);
    const heads = [...document.querySelectorAll('*')].filter(e => e.children.length === 0 && /^Posting (Mon|Tue|Wed|Thu|Fri|Sat|Sun), /.test(e.textContent.trim()));
    const out = [];
    for (const h of heads) {
      let c = h, block = null;
      for (let i = 0; i < 12 && c; i++) { c = c.parentElement; if (!c) break; if ([...c.querySelectorAll('*')].filter(e => heads.includes(e)).length > 1) break; block = c; }
      const body = (block ? block.textContent : '').replace(h.textContent, '').replace(/^\s*Feed post/, '').trim();
      const links = body.match(/https:\/\/lnkd\.in\/[A-Za-z0-9_\-]+/g) || [];
      out.push({ when: h.textContent.trim().replace(/^Posting /, ''), chars: body.length, links, sig: (await sha256(body.replace(/\s+/g, ''))).slice(0, 16), body });
    }
    return out;
  }

  // 8. Compare approved text with an extracted body, with lnkd.in short links mapped back to the approved URLs.
  async function compare(approvedText, extractedBody, urlMap) {
    const lnkd = /https:\/\/lnkd\.in\/[A-Za-z0-9_\-]+/g;
    const anyUrl = /https?:\/\/[^\s<>"')\]]+/g;
    const trimUrl = u => u.replace(/[.,;:!?]+$/, '');
    const ws = t => t.replace(/\s+/g, ' ').trim();
    let mapped = 0, unmapped = 0;
    const body = String(extractedBody).replace(lnkd, m => {
      let a;
      if (Array.isArray(urlMap)) a = urlMap[mapped];
      else if (urlMap && Object.prototype.hasOwnProperty.call(urlMap, m)) a = urlMap[m];
      mapped++;
      if (!a) { unmapped++; return m; }
      return a;
    });
    const aUrls = (String(approvedText).match(anyUrl) || []).map(trimUrl);
    const bUrls = (body.match(anyUrl) || []).map(trimUrl);
    const aNorm = ws(String(approvedText).replace(anyUrl, ' '));
    const bNorm = ws(body.replace(anyUrl, ' '));
    const urlsMatch = unmapped === 0 && aUrls.length === bUrls.length && aUrls.every((u, i) => u === bUrls[i]);
    return { match: aNorm === bNorm && urlsMatch, urlsMatch, approvedNorm: aNorm, bodyNorm: bNorm, sig: (await sha256(String(extractedBody).replace(/\s+/g, ''))).slice(0, 16) };
  }

  return { fill, clock, setWhen, dropCard, schedule, queue, extractScheduled, sha256, textOf, editor, compare };
})();

// Example:
// await LI.queue([{ day: 1, text: "First line\nSecond line\n\nApply: https://forms.gle/...", date: "11/23/2026", time: "3:30 PM", expect: "Mon, Nov 23, 3:30 PM" }]);
// const rows = await LI.extractScheduled(); console.table(rows.map(({ body, ...r }) => r));
