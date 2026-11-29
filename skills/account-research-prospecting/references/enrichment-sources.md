# Enrichment sources

Load in P2 and P3. Principle: public and first-party sources first; every field carries its source URL and read date; paid tools only after approval; stay inside each site's terms.

## Source ladder (use in this order)
1. **First-party:** CRM, website analytics, prior replies, event lists the client collected with consent.
2. **Primary public:** the account's own website, careers page, newsroom, annual or integrated report, investor presentations, regulatory filings, tender portal notices, product docs and changelogs.
3. **Official registries:** company registries and filings (jurisdiction specific), stock exchange disclosures, government procurement portals, trademark and patent databases.
4. **Reputable secondary:** trade press, industry bodies, conference programs, analyst summaries (cite the outlet and date).
5. **Public professional profiles:** read-only, under platform rules; follow `linkedin-prospecting` for mechanics. Never scrape beyond what the platform allows; never bypass login walls, CAPTCHAs or rate limits.
6. **Paid databases and enrichment APIs:** only with [APPROVAL] stating the vendor, cost, fields and records. Not default.

## Field-to-source map
| Field | Best source | Fallback | Confidence rule |
|---|---|---|---|
| Legal name, jurisdiction, registration number | Official registry | Website footer, filings | Confirmed only from registry |
| Domain, parent, subsidiaries | Company site, filings | Registry, press | Confirmed from the site or filings |
| Size band (employees) | Filings, company statement | Public profile count | Likely unless stated by the company |
| Revenue or funding | Filings, press release | Reputable press | Confirmed only from primary; otherwise Likely with outlet and date |
| Tech stack | Job requirements, docs, integration pages, public status pages | Public code or tag detection | Likely; never Confirmed without a company statement |
| Priorities and pains | Annual report, executive interviews, earnings call transcripts | Press | Quote the line; label Inferred if you paraphrase an implication |
| People and roles | Company team page, filings, conference speaker lists, press | Public profiles | Confirmed if two independent sources agree or the company site states it |
| Business email pattern | Company's published addresses, contact page | Verified by a permitted check at send time | Do not guess addresses and send; see `outbound-sequences/references/deliverability.md` |
| Phone | Company switchboard published on its site | none | Business numbers only; check calling rules in `outbound-sequences/references/compliance.md` |

## Extraction method
1. State the question before fetching ("Does this account have an open role in function F?").
2. [WEB_FETCH] the specific page; capture the URL, read date and the smallest quote that proves the point.
3. For listings (tenders, job boards) read the posting date and closing date; record both.
4. For structured sets use [CODE] to normalise (company names, domains, dates) and validate.
5. Record contradictions between sources; do not average them; prefer the primary source and flag the conflict.
6. Stop on a login wall, CAPTCHA, 403 or 429. Log it, switch source, and report; never retry in a loop.

## Legal and ethical limits
- Collect only business-context data needed for the stated purpose (data minimisation). Do not collect special-category data (health, religion, politics, sexuality, ethnicity), family details, home addresses or personal social posts.
- Respect robots.txt and site terms. Do not scrape sites that prohibit it. Do not use leaked or purchased-without-provenance lists.
- Personal data of people in the EU, UK and India is regulated even when public; see `outbound-sequences/references/compliance.md` for lawful basis and notice duties. Keep a record of source and purpose per person (provenance field) so a data-subject request can be answered.
- Do not store personal data in this repository. Records live in the engagement data room and the client's systems only.
- Government affiliation: flag any government department, public-sector undertaking or official and apply the client's rule (default: exclude).

## Source logging (append to `60_execution/account-research-prospecting__activity.jsonl`)
```json
{"ts":"ISO-8601","account":"slug","query":"string used","source":"url","fields":["field"],"result":"hit|miss|blocked","note":""}
```
Log failed queries too; the next run reads this to avoid repeating dead ends and to improve query strings.

## Freshness
Stamp every record with `data_as_of`. Default re-verify rules: signals per window in `references/signal-library.md`; people roles every 90 days; firmographics every 180 days. Do not send on a role verified more than 30 days ago without a re-check (default).
