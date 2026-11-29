# Deliverability

Load in P2 and P7. Deliverability is a precondition. Facts in the requirements table were read from the providers' pages on 2026-11-29 (re-verify before use; providers change enforcement dates).

## Provider requirements (as published)
| Provider | Scope | Requirements | Source |
|---|---|---|---|
| Gmail (Google) | "Bulk sender" is a sender of close to 5,000 or more messages a day to personal Gmail accounts, counted across the primary domain; the status does not expire. Authentication hygiene is advised for all senders. | SPF and DKIM must pass; the From domain must align with SPF or DKIM; a DMARC record with at least p=none; TLS; one-click unsubscribe for marketing mail (RFC 8058 List-Unsubscribe-Post header with an HTTPS URL; mailto or landing-page links do not qualify); Google recommends honoring unsubscribes within 48 hours; keep the user-reported spam rate below 0.1 percent and never reach 0.3 percent. Enforcement ramped up in November 2025 with temporary and permanent rejections of non-compliant mail. | Google, Email sender guidelines FAQ, support.google.com/a/answer/14229414 |
| Yahoo | Similar bulk-sender rules since 2024 | Authentication, one-click unsubscribe, low complaint rate (verify current text) | Provider page; re-verify |
| Microsoft Outlook.com, Hotmail, Live | More than 5,000 messages a day to Microsoft consumer domains | SPF, DKIM and DMARC (at least p=none) must pass with alignment; enforcement began 5 May 2025, with non-compliant mail first routed to Junk and rejection to follow (reporting differs on rejection timing) | Microsoft Tech Community announcement; Mailjet and Mailgun summaries, 2025; re-verify |

GTM-OS rule: apply all of the above at every volume, because outbound from a small domain is the most exposed to reputation damage, and because Tier 1 and 2 volumes will be small and reputation-sensitive.

## Setup checklist (status Pass, Fail, Unknown; Unknown blocks sending)
1. **Sending domain.** Use a domain or subdomain the client owns, closely related to the brand; protect the primary domain by using a separate sending subdomain or a sibling domain for cold outbound where the volume or risk warrants. Do not register look-alike domains to deceive. Disclose the real company in the footer.
2. **SPF** record includes only the actual sending services; stays under the 10-lookup limit; ends with a softfail or fail mechanism per provider advice.
3. **DKIM** signing enabled with 2048-bit keys where supported, selector per sending service, aligned to the From domain.
4. **DMARC** published at the organizational domain: start `p=none` with reporting (rua), review reports, move to `quarantine` then `reject` when all legitimate sources pass.
5. **Alignment** of From domain with SPF or DKIM domain verified with test sends and header inspection.
6. **TLS** in transit; valid reverse DNS (PTR) for dedicated IPs; consistent From name and address.
7. **List-Unsubscribe and List-Unsubscribe-Post** headers on marketing-type mail, plus a visible opt-out sentence. Cold one-to-one business mail still carries a visible opt-out.
8. **Monitoring:** Google Postmaster Tools and Microsoft SNDS or equivalents for the domain; seed-inbox placement tests; bounce and complaint dashboards; DMARC report parser.
9. **Complaint feedback loops** where offered; process complaints as opt-outs immediately.
10. **Mailbox hygiene:** real human mailbox, signature with name, role, company, address; replies monitored; no "no-reply" address on outreach.

## Warm-up and ramp (defaults; adjust to monitored reputation)
| Week | Max new first-touch emails per mailbox per day | Notes |
|---|---|---|
| 1 | 5 to 10 | Send to engaged or known contacts and partners first; generate real replies |
| 2 | 10 to 15 | Add Tier 1 and 2 prospects |
| 3 | 15 to 20 | Review placement tests |
| 4 onward | 20 to 30 (default cap) | Never exceed without a clean 2-week record |
Scale with more mailboxes only when each mailbox stays inside the cap and the total stays well under provider bulk thresholds. Do not use fake warm-up networks or engagement pools to inflate reputation; they violate provider terms and can cause blocks. Do not rotate domains to evade filters.

## Volume and content rules
- Hard cap per mailbox per day: 30 total outbound including follow-ups (default).
- Per-recipient-domain cap: no more than 3 people at one company in the first week (default).
- Content: plain text or minimal HTML; no tracking pixels by default (open data is unreliable and pixels hurt trust); at most one link, ideally none in touch 1; no attachments; no link shorteners; no all-caps, no spam trigger phrases; reasonable length.
- Send in small batches, spaced through working hours in the recipient's time zone; avoid weekends and holidays unless the segment is known to work then.
- Do not send the same text to many people at once; vary by personalisation tier.

## Health thresholds and stop rules (defaults)
| Metric | Healthy | Warning | Stop |
|---|---|---|---|
| Hard bounce rate per batch | below 1 percent | 1 to 2 percent | above 2 percent |
| Spam complaint rate | below 0.1 percent | 0.1 to 0.3 percent | at or above 0.3 percent (Google's published ceiling) |
| Placement test inbox rate | consistent | falling | spam placement on 2 consecutive tests |
| Opt-out rate per touch | below 2 percent | 2 to 5 percent | above 5 percent |
On Stop: pause the mailbox, remove the cause (list quality, copy, volume), run the checklist, resume at half volume after 7 clean days. Log in `60_execution/outbound-sequences__deliverability-checklist.md`.

## List hygiene (also see `account-research-prospecting/references/dedupe-and-hygiene.md`)
- Verify with a permitted tool; drop invalid and role-based addresses for personalised tiers; treat catch-all domains as risky.
- Never send to guessed addresses without verification.
- Suppress hard bounces at once; soft bounces after one retry.
- Remove inactive non-responders after the sequence ends; do not recycle them for 90 days.

## What not to do
Buy lists; scrape and blast; use deceptive domains; use open tracking as the success metric; run engagement pods or warm-up services that simulate engagement; ignore DMARC reports; send before the Unknown items are resolved.
