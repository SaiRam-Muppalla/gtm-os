# Platform safety

Rules for acting on third-party platforms and for contacting people: no paid features by default, no bypassing controls, terms-respecting automation, channel limits and compliance pointers. Version 1.0.0. Platform facts here change often; each one carries its source and must be re-verified before you rely on it.

## 1. Defaults
1. Free features only. Agents never propose or offer a paid or premium feature. If the user asks for one unprompted, a separate single-question confirmation follows (`autonomy-and-approvals.md` §6); a bundled yes never counts.
2. Anything with a Premium label, upsell or payment prompt counts as premium, including features that look free. On Premium accounts a platform may badge ordinary features as Premium; treat a badged feature as premium and get the second confirmation.
3. Act only on the client's own accounts and sessions, granted for this engagement. Never create accounts, switch accounts or use another person's session.
4. Human pace, low volume, serialized: one action at a time, verified before the next.
5. A human approves every contact and every publish: the exact list and the exact text.

## 2. Never bypass
Stop, record the exact message and time, and report. Do not retry in a loop, switch network or account, or upgrade.
- CAPTCHAs, "verify you are human" checks, security checkpoints.
- Login walls and authwalls (including signed-out pages that start demanding a login after a few views).
- Rate limits: HTTP 429, "you're doing that too much", invitation-limit or weekly-limit notices, restricted-account warnings.
- robots rules and terms that disallow automated fetching. For example, LinkedIn help-center pages refused automated fetch in this build session (robots-disallowed, 2026-11-29); read such pages in the signed-in browser at human pace or treat the fact as Unknown.
- Paywalls and access controls on content or data.

## 3. Terms-respecting automation
1. Allowed: a human-initiated session in the client's own browser, reading pages, filling the composer with approved text, and small read-only scripts that extract what is on screen and self-check (they stop with an error rather than guess).
2. Not allowed: headless bulk crawling of a platform, page-looping scripts, unattended bots, third-party automation tools the platform prohibits, parallel sessions sending from the same account, fake engagement.
3. Before any session that sends, confirm no other session or tool is sending from the same account. If unknown, record `other_session_sending: unknown` and use the lower pace.
4. Session length: at most 45 minutes of active sending (default), then rest.
5. If the platform's interface changes and a step cannot be confirmed on screen, stop. Do not guess clicks.

## 4. LinkedIn specifics
| Item | Default rule | Source and status |
|---|---|---|
| Daily invites | At most 20 a day (default), hard ceiling 25; working days only | Founder field rule (2026); vendor guidance suggests up to 20 a day (lemlist help center, 2026; re-verify before use) |
| Weekly invites | Plan for at most 80 a week (default) | Vendor reports put the platform cap at roughly 100 per rolling week (lemlist help center, 2026; re-verify before use). LinkedIn does not publish it |
| Pause between sends | 60-180 seconds (default) | Default |
| Connection-note length | Plan for 200 characters; some Premium accounts allow 300 | Vendor help center (lemlist, 2026; re-verify before use); founder field notes |
| Free personalized-note quota | Free accounts may be capped on personalized notes per month; one vendor reports 5 to 10 (Dripify help center, 2026; re-verify before use). Check the real state at G0 | Vendor |
| Pending-invite backlog | Keep it small; a large backlog plus another sending session raises weekly-limit risk. Withdrawing stale invites (older than 21 days, default) needs approval | Founder field notes; vendor guidance suggests withdrawing after 7 to 14 days and keeping pending under 25% of 60-day sends (lemlist help center, 2026; re-verify before use) |
| InMail, Sales Navigator, Boost, promoted posts, paid job posts, ads | Never proposed. Only on an unprompted user request plus a separate single-question confirmation | Founder rule |

G0 channel check (record in `state.json` `channel_constraints`). With no signed-in browser session, record each item `unknown (not observed)`: G0 blocks execution only; drafting continues on defaults (free tier, 200 characters) with unverifiable rows labelled Inferred; G0 plus re-verification must pass before any send.
1. Account tier (free or premium) as shown on the account.
2. Open one invite dialog on a non-target (or lowest-priority) profile, read the note counter and any Premium label, then press Cancel. Never press any send control during the check.
3. Pending-invite count (from the sent-invitations page) and the oldest pending age.
4. Whether another session or tool is sending from the account.
5. Remaining personalized-note quota if the interface shows it.

Execution rules:
- Search with simple 2-4 word strings (role + domain + city), then narrow one term at a time. Never use boolean or OR strings. Log which strings worked or failed.
- Search accounts first ("<org> <role>"), then broad keyword searches.
- `Pending` means skip. `Connect` may sit under More on Follow-mode profiles. `Message` on a 2nd or 3rd degree profile is a paid path: skip.
- On any unwanted dialog press Cancel or Dismiss. Never press "Send without a note" when a note was approved.
- Verify each send on screen (button shows Pending), log it, then wait before the next.
- Mechanics, scripts and the full send procedure: `linkedin-prospecting`; content scheduling: `linkedin-content-engine`.

## 5. Email and messaging compliance pointers
This is operating guidance, not legal advice. Before any cold outreach into a country, the agent verifies the current law for that country from an official source, records the determination with its date in `decisions.md`, and includes it in the consolidated ask. Detailed rules by jurisdiction and channel: `outbound-sequences/references/compliance.md`.
- United States (CAN-SPAM): no exception for business-to-business email; no false or misleading headers or deceptive subject lines; identify the message as an ad; include a valid physical postal address; tell recipients how to opt out; honor opt-outs within 10 business days; you stay responsible for others sending on your behalf (FTC, "CAN-SPAM Act: A Compliance Guide for Business", ftc.gov, retrieved 2026-11-29; re-verify before use).
- European Union and United Kingdom: GDPR or UK GDPR for personal data, plus national e-privacy rules (UK: PECR). Rules for business email differ by country and recipient type; default to Hold until verified.
- Canada (CASL): consent-based, including business email; verify before sending.
- India: Digital Personal Data Protection Act 2023 and DPDP Rules 2025, notified in November 2025 with a phased rollout over 12 to 18 months (YourStory, Nov 2025; re-verify before use). Telecom rules apply to SMS and calls.
- WhatsApp, SMS and phone: verify the platform's business-messaging policy and local telecom rules before any business-initiated message. Default: no cold WhatsApp or SMS.
- Every marketing email: truthful sender identity, a working opt-out, honored across channels within 2 working days (default internal deadline, stricter than most legal outer limits).
- Keep a suppression list in `60_execution/` forever. Never contact a suppressed person. Never delete an opt-out.

## 6. Scraping and data ethics
1. Public data only, read at human pace, from pages the client's session may view. No private groups, no data behind controls you would have to bypass.
2. Collect the minimum fields the engagement needs (prospect schema). No sensitive categories (health, religion, politics, sexuality, ethnicity, finances, family).
3. No personal emails or phone numbers unless the client supplied them with a basis. Never guess or enrich contact details without approval and a recorded basis.
4. No purchased or rented lists of unknown provenance. Buying any data needs approval and a compliance check.
5. Record provenance per person: source URL, date read, purpose, contact basis.
6. Never copy another person's text as your own. Study structure, not words.
7. Retention: delete or anonymize personal data at engagement close if the profile or client says so; keep suppression records.

## 7. Stop conditions (any one stops execution)
Invitation or weekly limit notice · CAPTCHA or checkpoint · authwall · restricted or unusual-activity warning · any Premium or payment prompt · a text-hash mismatch · a recipient mismatch on screen · three consecutive failures · an approval expiry · a revocation.
On stop: log the line with `exception` and `error`, update `state.json` with a blocker, report the exact message, and continue only other authorized work.
