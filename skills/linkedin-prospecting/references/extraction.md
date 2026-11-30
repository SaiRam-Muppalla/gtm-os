# Extraction: reading search results safely

Load at P3. Tool: `scripts/people-search-extract.js` (read-only).

## 1. Run it
1. Open the people search page yourself at human pace, scroll the cards you want into view.
2. [BROWSER] inject the script into the page. It returns `{ ok, error, page, at, count, warnings, rows }` and stores it in `window.__peopleExtract`.
3. If `ok` is false: read `error`. Do not use `rows`. Causes and actions below.
4. Validate: compare the first 3 rows with the screen (name, headline, degree, button). Record "validated 3 of N" in the search log. If any mismatch, stop and fix before using the rest.
5. Run once per results page. Do not loop pages with a script; move to the next page by hand only when needed.

## 2. Row fields
`slug, url, name, headline, location, degree (1st / 2nd / 3rd+), button (Connect / Follow / Message / Pending / Unknown), connectInMore, premiumHint, evidence`.
Schema mapping when storing rows (`prospect.schema.json`): `connectInMore` -> `connect_in_more`; `premiumHint` -> `premium_hint`; `button` -> `button_state`; `url` -> `profile_url`; `evidence` (card text) -> an entry in `evidence`.

## 3. Interpreting button state
| Button | Meaning | Action |
|---|---|---|
| Connect | Invite available | Eligible if other checks pass. |
| Follow (connectInMore true) | Follow-mode profile; Connect may sit under More | Verify on the profile page: More > Connect. If Connect is absent, skip. |
| Message | Often already connected or a messaging option | If degree is 1st: already a connection, route to follow-up, not invite. If 2nd/3rd with Message: do not use InMail (paid); skip. |
| Pending | Invite already sent | Skip. |
| Unknown | Not readable | Verify by eye; do not guess. |
`premiumHint: true` means the card mentions Premium or InMail. Never act on a Premium-labelled option.

## 4. Self-check failures
| Error | Meaning | Action |
|---|---|---|
| `login wall or checkpoint` | Authwall or verification page | Stop. Report. Never bypass. |
| `not a people search page` | Wrong page | Open people search results first. |
| `no profile links found` | Results not rendered or markup changed | Scroll, wait, retry once; else read by eye and log "extractor failed". |
| `could not isolate result cards` or `no result card has a degree marker` | Card structure changed | Read by eye; update the script only in a development pass and re-test. |
| `selectors degraded` | Over half the rows lack name, headline or button | Do not use rows; verify by eye; log the failure. |

Regression test: `scripts/tests/run_people_search_tests.py` (fixture `people-search-fixture.html`). Re-run it after any change to the extractor. Links inside "mutual connection" or "follows you" lines are ignored for card isolation, and rows without a degree marker are dropped with a warning.

## 5. Evidence rules
- The `evidence` field (card text, max 400 characters) is the source for any personalisation claim. For Tier A/B, open the profile and capture 2-3 lines of the About, current role and recent activity as additional evidence, in your own words plus a short quote only if needed.
- Label each row: Proven (seen on the profile today) / Inferred (headline only) / Unknown.
- Record the date seen. Roles change.

## 6. Data handling
- Store rows in `20_research/linkedin-prospecting__prospects-raw.json` using the field names of `gtm-os/references/schemas/prospect.schema.json`; extra fields (button state, evidence) go in the schema's notes or evidence field.
- Dedupe by slug (lowercase). Keep the first-seen search string as `source`.
- No emails or phone numbers are collected or stored. Do not contact people outside LinkedIn from this skill.
- Delete raw data at engagement close if the client asks.
