/**
 * people-search-extract.js
 * READ-ONLY console script: extracts the people-search result cards that are currently visible on screen into JSON.
 * It never clicks, types, scrolls, navigates or sends anything. It only reads the DOM of the page you already opened.
 * TEST STATUS: verified in headless Chromium (Playwright) on a synthetic, fictional DOM with 10 result cards, including mutual-connection and
 * "follows you" links and the failure paths: `python3 -I scripts/tests/run_people_search_tests.py` (29 Nov 2026). It has NOT
 * been run against live LinkedIn markup: on first use, compare the first 3 rows with the screen and log the result in the engagement.
 *
 * HOW TO RUN [BROWSER]
 *   1. In the signed-in browser, open a people search yourself, e.g. https://www.linkedin.com/search/results/people/?keywords=...
 *      Scroll the results into view (human pace) so the cards you want are rendered.
 *   2. Paste this file into the DevTools console (or inject it with the browser tool's JavaScript executor).
 *   3. It returns (and stores in window.__peopleExtract) one object:
 *        { ok, error, page, at, count, warnings[], rows[] }
 *      row = { slug, url, name, headline, location, degree, button, connectInMore, premiumHint, evidence }
 *        slug        profile slug from /in/<slug>
 *        degree      '1st' | '2nd' | '3rd+' | null
 *        button      'Connect' | 'Follow' | 'Message' | 'Pending' | 'Unknown'  (primary action visible on the card)
 *        connectInMore  true when the card shows Follow (or no Connect) and a More menu, i.e. Connect may sit under More
 *        premiumHint    true when the card text mentions Premium or InMail (never act on that card's Premium features)
 *        evidence    the card text, whitespace-collapsed, max 400 chars (the source for any personalisation claim)
 *
 * SELF-CHECKS (it returns ok:false with an error string instead of guessing)
 *   - not on /search/results/people            -> 'not a people search page'
 *   - URL contains authwall, login, checkpoint -> 'login wall or checkpoint: stop and report, do not bypass'
 *   - zero /in/ profile links                  -> 'no profile links found (markup changed or results not rendered)'
 *   - no card groups resolved                  -> 'could not isolate result cards'
 *   - cards resolved but none shows a degree marker (1st/2nd/3rd) -> 'no result card has a degree marker (markup changed)'
 *   - more than half the rows lack a name or a headline, or more than half have button 'Unknown'
 *                                              -> 'selectors degraded: ...' (rows are still returned under `rows` for inspection)
 *   Minor issues (a missing location, a duplicate slug) are listed in `warnings`.
 *
 * HOW CARDS ARE FOUND (no brittle class names)
 *   For every a[href*="/in/"], climb parents until the ancestor would contain a second distinct profile slug; the last ancestor
 *   with exactly one slug is the card. Secondary links are ignored when counting slugs and when seeding cards: an /in/ anchor that
 *   sits inside a short block (under 160 characters) whose text matches /mutual connection|follows you/i and that shows no degree
 *   marker (for example "Alex Doe and 3 other mutual connections") is a mention of another person, not a result card.
 *   Rows without a degree marker are dropped (counted in warnings), because every real people-search card shows one. Text lines are then parsed around the degree marker ("2nd" etc.):
 *   name = line(s) before it, headline = next line, location = line after that. Buttons are matched by visible text or aria-label.
 *
 * GUARDRAILS
 *   Read-only. Own session. Human pace: extract at most once per results page, then move on; do not loop through pages with a script.
 *   Not for bulk scraping; automated collection at scale is against LinkedIn's terms. Never open invite dialogs from here.
 *   Treat the output as personal data: keep it in the engagement data room, no sharing outside the engagement.
 */
(() => {
  const out = { ok: false, error: null, page: location.href, at: new Date().toISOString(), count: 0, warnings: [], rows: [] };
  const fail = (m) => { out.error = m; window.__peopleExtract = out; return out; };
  const vis = (el) => !!(el && el.getClientRects().length);
  const clean = (s) => (s || '').replace(/\s+/g, ' ').trim();

  if (/authwall|\/login|checkpoint|uas\/login/i.test(location.href)) return fail('login wall or checkpoint: stop and report, do not bypass');
  if (!/\/search\/results\/people/.test(location.pathname)) return fail('not a people search page (open linkedin.com/search/results/people/ first)');

  const slugOf = (href) => { const m = (href || '').match(/\/in\/([^/?#]+)/); return m ? decodeURIComponent(m[1]) : null; };
  const links = [...document.querySelectorAll('a[href*="/in/"]')].filter((a) => slugOf(a.getAttribute('href')));
  if (!links.length) return fail('no profile links found (markup changed or results not rendered)');

  const MENTION = /mutual connections?|follows? you/i;
  const DEGREE_ANY = /\b(1st|2nd|3rd)\b/i;
  // Secondary link: a mention inside a short "mutual connection(s)" / "follows you" block, never a card's own profile link.
  const isMention = (a) => {
    let n = a;
    for (let i = 0; i < 6 && n && n !== document.body; i++, n = n.parentElement) {
      const t = clean(n.innerText || n.textContent || '');
      if (t.length >= 160) break;
      if (MENTION.test(t) && !DEGREE_ANY.test(t)) return true;
    }
    return false;
  };
  const primaryLinks = links.filter((a) => !isMention(a));
  if (!primaryLinks.length) return fail('could not isolate result cards (only mutual-connection links found)');
  const slugsIn = (el) => new Set([...el.querySelectorAll('a[href*="/in/"]')].filter((a) => primaryLinks.includes(a)).map((a) => slugOf(a.getAttribute('href'))).filter(Boolean));
  const cards = new Map();
  for (const a of primaryLinks) {
    const slug = slugOf(a.getAttribute('href'));
    if (cards.has(slug)) continue;
    let node = a, best = null;
    for (let i = 0; i < 14 && node && node.parentElement; i++) {
      const up = node.parentElement;
      if (up === document.body || up.tagName === 'MAIN') break;
      const s = slugsIn(up);
      if (s.size > 1) break;
      best = up; node = up;
    }
    if (best && vis(best)) cards.set(slug, best);
  }
  if (!cards.size) return fail('could not isolate result cards');

  const DEG = /^\W{0,4}(1st|2nd|3rd\+?)\b/i;
  const NOISE = /^(Connect|Follow|Message|Pending|More|Following|Send profile in a message|Save in Sales Navigator|.*mutual connection.*|.*follows? you.*|Current:.*|Past:.*|Summary:.*|Skills:.*|Provides services.*)$/i;

  const buttonState = (card) => {
    const els = [...card.querySelectorAll('button, a[role="button"], a')].filter(vis);
    const label = (e) => clean(e.getAttribute('aria-label') || e.innerText || '');
    const has = (re) => els.some((e) => re.test(label(e)) || re.test(clean(e.innerText)));
    const more = els.some((e) => /^More( actions)?$/i.test(label(e)) || /^More$/i.test(clean(e.innerText)));
    let button = 'Unknown';
    if (has(/^Pending$|^Withdraw|Pending,? click to withdraw/i)) button = 'Pending';
    else if (has(/^Connect$|^Invite .* to connect/i)) button = 'Connect';
    else if (has(/^Follow(\s|$)/i) && !has(/^Following/i)) button = 'Follow';
    else if (has(/^Message(\s|$)/i)) button = 'Message';
    return { button, connectInMore: button !== 'Connect' && button !== 'Pending' && more };
  };

  const seen = new Set();
  for (const [slug, card] of cards) {
    const raw = card.innerText || '';
    const lines = raw.split('\n').map(clean).filter(Boolean).filter((l, i, arr) => l !== arr[i - 1]);
    const di = lines.findIndex((l) => DEG.test(l));
    let name = null, headline = null, location_ = null, degree = null;
    if (di >= 0) {
      degree = (lines[di].match(DEG)[1] || '').toLowerCase().replace('3rd', '3rd+').replace('3rd++', '3rd+');
      name = lines.slice(0, di).filter((l) => !/^View .* profile$/i.test(l))[0] || null;
      const rest = lines.slice(di + 1).filter((l) => !NOISE.test(l));
      headline = rest[0] || null;
      location_ = rest[1] || null;
    } else {
      const rest = lines.filter((l) => !NOISE.test(l) && !/^View .* profile$/i.test(l));
      name = rest[0] || null; headline = rest[1] || null; location_ = rest[2] || null;
    }
    if (degree === null) { out.warnings.push('dropped, no degree marker: ' + slug); continue; }
    const b = buttonState(card);
    if (seen.has(slug)) { out.warnings.push('duplicate slug skipped: ' + slug); continue; }
    seen.add(slug);
    if (!location_) out.warnings.push('no location parsed for ' + slug);
    out.rows.push({
      slug, url: 'https://www.linkedin.com/in/' + slug + '/', name, headline, location: location_, degree,
      button: b.button, connectInMore: b.connectInMore, premiumHint: /premium|inmail/i.test(raw),
      evidence: clean(raw).slice(0, 400),
    });
  }

  out.count = out.rows.length;
  const n = out.rows.length;
  if (!n) return fail('no result card has a degree marker (markup changed or results not rendered); verify by eye, do not guess');
  const noName = out.rows.filter((r) => !r.name).length;
  const noHead = out.rows.filter((r) => !r.headline).length;
  const unk = out.rows.filter((r) => r.button === 'Unknown').length;
  if (noName > n / 2 || noHead > n / 2 || unk > n / 2) {
    out.error = `selectors degraded: ${noName}/${n} without name, ${noHead}/${n} without headline, ${unk}/${n} with unknown button; verify on screen, do not use these rows`;
    window.__peopleExtract = out;
    return out;
  }
  out.ok = true;
  window.__peopleExtract = out;
  return out;
})();
