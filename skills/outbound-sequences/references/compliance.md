# Compliance by jurisdiction and channel

Load in P1 and P5. This is operating guidance, not legal advice. Facts below were checked against primary or authoritative sources on 2026-11-29 (re-verify before use); laws change and member-state rules differ. For any send into a regime marked "counsel", get the client's counsel to confirm the approach once per campaign type. When uncertain, treat the recipient as the stricter case, or Hold.

## Universal rules (apply everywhere)
1. Identify the sender truthfully: real name, real company, real reply address. No spoofed or misleading headers, no fake "Re:" or "Fwd:" subjects.
2. Give a working opt-out in every marketing message and honor it fast and across channels (default internal deadline 2 working days; legal deadlines below are outer limits).
3. Relevance to the recipient's business role. Do not message people about matters unrelated to their function.
4. Data minimisation: collect only business-context data needed; keep source, purpose and date per person (provenance).
5. Keep suppression records forever; never delete an opt-out to "clean" a database.
6. No purchased or rented lists of unknown provenance. No scraping that breaks site terms.
7. Honest claims only (`gtm-os/references/protocols/evidence-and-claims.md`). Misleading claims are a legal risk as well as a trust risk.
8. Humans approve the exact list and text before any send.

## Decision table: can we contact this person on this channel?
| Question | If no | If yes |
|---|---|---|
| Is the jurisdiction known? | Hold | Continue |
| Is the recipient on suppression? | Block | Continue |
| Does the channel and recipient type have a lawful basis (table below)? | Block or Hold | Continue |
| Are identification and opt-out present in the text? | Fix | Continue |
| Is the message relevant to the person's role? | Rewrite or drop | Continue |
| Is the approval on file for this exact list and text? | Request approval | Send |

## Regime summary (email, B2B cold outreach)
| Jurisdiction | Core rule for B2B marketing email | Required elements | Penalty reference | Source (checked 2026-11-29) |
|---|---|---|---|---|
| United States (CAN-SPAM) | Opt-out model: no prior consent needed, but no exception for B2B email. | Accurate headers; honest subject; identify as advertisement; valid physical postal address; clear opt-out; honor opt-out within 10 business days with no fee or extra info; you remain responsible when you hire others to send. | Up to 53,088 US dollars per violating email (annual inflation-adjusted figure; verify the current one). | FTC, CAN-SPAM Act: A Compliance Guide for Business, ftc.gov |
| United Kingdom (PECR + UK GDPR) | Corporate subscribers (companies, LLPs, Scottish partnerships, some public bodies): PECR consent rule does not apply, but sender identity and a valid opt-out address are required, and the ICO recommends honoring opt-outs and keeping a do-not-email list. Sole traders and some partnerships are individual subscribers: consent or the narrow soft opt-in is required. If unsure, treat as an individual. UK GDPR applies to named-person data; legitimate interests is often the basis but needs the three-part test; the right to object to direct marketing is absolute. | Identity; valid opt-out; lawful basis and privacy notice for personal data; objection honored. | PECR fines increased to UK GDPR levels (up to 17.5 million pounds or 4 percent of global turnover) from 5 Feb 2026 under the Data (Use and Access) Act. | ICO business-to-business marketing guidance, ico.org.uk (notes it is under review for the Act); Clifford Chance, Feb 2026 |
| EU member states (ePrivacy Directive + GDPR) | Rules differ by country (some require prior consent even for B2B named-person email; others allow B2B opt-out with a relevance test). Treat as counsel-required by country; default to Hold for cold email into the EU unless counsel has cleared the country and the use of legitimate interests. | As UK plus national rules. | GDPR fines up to the higher of 20 million euros or 4 percent turnover (Art. 83; re-verify before use). | Country regulator guidance; counsel |
| Canada (CASL) | Consent-based, including B2B. Implied consent is possible for conspicuously published business addresses only if there is no "do not send" statement and the message relates to the person's business role; the sender must be able to prove both. Existing business relationship implied consent lasts 2 years after a purchase or contract and 6 months after an inquiry. | Sender identification and an unsubscribe mechanism in every message; stop within 10 business days of a request. | Substantial administrative penalties (check the current maximum with counsel). | CRTC, CASL guidance on implied consent, crtc.gc.ca |
| India (DPDP Act 2023 and DPDP Rules 2025) | The Rules were notified on 13 Nov 2025 and phase in: Board provisions immediately, consent-manager registration after about 12 months (about Nov 2026), and most data-fiduciary duties (notice, security safeguards, breach reporting, erasure) after about 18 months (about May 2027). Treat public business contact data carefully: give notice and an easy opt-out, and keep purpose limited. Sector rules may add to this (telecom commercial communications rules apply to SMS and calls; see below). | Notice of purpose, easy withdrawal, security safeguards, honor erasure. | Penalties up to 250 crore rupees per breach for data fiduciaries under the Act (as reported; re-verify). | Government notification summaries (Legal500, Nov 2025; YourStory, Nov 2025); counsel to confirm phasing and effect |
| Other (Australia, Singapore, UAE, others) | Not covered here. | Default: Hold. | n/a | Research the regime with [WEB_SEARCH] and add it to the engagement's compliance notes |

Notes:
- "Checked" means the source text was read in this session via fetch; the rows for EU member states and the India telecom rules rest on general knowledge and need verification before reliance.
- Regimes change. Date-stamp every compliance decision in `00_engagement/decisions.md`.

## Channel rules
### Email
- Must include: sender identity, physical address where required (US), an opt-out that works, an honest subject.
- Consumer-mailbox providers add technical requirements; see `references/deliverability.md`.
- Default footer block: sender name, company, postal address, one-line reason for contact ("You are receiving this because ..., based on <public source>"), and a plain opt-out sentence plus the header-based one-click unsubscribe.
- Never tell a recipient to reply "unsubscribe" as the only route if that route is not processed within the deadline.

### LinkedIn
- Follow platform rules and `linkedin-prospecting`. Free features only; never use InMail, Sales Navigator, Boost or other paid tiers without the explicit instruction and second confirmation. Connection notes are personal-data processing: same relevance and opt-out discipline. Stop on limits; do not bypass.
- Do not send mass or automated messages that violate the platform's rules; a human approves the exact text; sends are serialised.

### Phone
- Calls to business numbers: check the do-not-call or preference regimes of the jurisdiction (for example national registries) and calling-time rules before any call; many regimes treat individuals and businesses differently. Record the basis. Disclose identity and purpose at the start; stop when asked.
- Automated or prerecorded calls and AI voice agents are heavily regulated in several jurisdictions; do not use them for cold calls without counsel.
- Recording requires disclosure and, in some places, consent from all parties.
- India: commercial communication via calls and SMS is subject to telecom preference rules; registered telemarketer routes apply (verify before use).

### WhatsApp and messaging apps
- The WhatsApp Business Platform requires opt-in before a business messages a person: the opt-in must state that the person is opting in to hear from the business and name the business, and it may be collected off-platform (website, SMS, in person, phone). Source: Meta for Developers, "Get opt-in for WhatsApp", checked 2026-11-29 (re-verify before use).
- Rule for GTM-OS: no cold WhatsApp. Use only where the person gave a number to the client with the contact purpose clear (opt-in on record), or the prospect started the conversation, or a warm introducer connected you and the person agreed to be contacted there. Record the basis.
- Do not message groups the client does not own with promotional text; in groups where the client is a legitimate member, follow group rules and add value first; get approval for the exact text.
- Use a business-registered number; template and 24-hour window rules apply for API use.

### SMS
- Consent and sender-registration rules vary widely (for example telecom and consumer-protection regimes). Default: Block outbound SMS for cold outreach.

## Data subject and notice duties
- When the first message is sent to a person whose data was not collected from them, include or link a short notice: who we are, why we have your data, source, how to object. Required under GDPR-style regimes and good practice elsewhere.
- Access, correction, erasure and objection requests: acknowledge in 1 working day (default), complete within the statutory period or 30 days, whichever is shorter (default).
- Keep a processing record per list: purpose, basis, source, retention, who has access.

## Compliance record per campaign (`60_execution/outbound-sequences__compliance-record.md`)
```
Campaign / Date / Jurisdictions covered / Channels / Basis per jurisdiction and recipient type
Counsel consulted? (Y/N, scope) / Notice text used / Opt-out mechanism and deadline / Suppression source and date
Blocked and Hold counts with rule / Open risks / Approver
```

## Red lines
Never: send without approval; use misleading sender or subject; buy lists; email individuals in consent regimes without a basis; ignore an opt-out; use paid LinkedIn features without the double confirmation; bypass platform limits; message government-affiliated people when the profile forbids it; contact minors or students as buyers.
