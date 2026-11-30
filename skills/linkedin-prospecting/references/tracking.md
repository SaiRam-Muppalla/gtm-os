# Tracking and learning

Load at P11. Source of truth: the outreach log (jsonl) joined with the scored prospects and messages.

## 1. Data model
Join key: `slug`. Tables (fields follow the repo schemas: `prospect`, `message`, `outreach-log`):
- prospects: slug, name, organization, role, segment, tier, score, search method (account-based / keyword), source string.
- messages: slug, variant, text_hash, character count, QA scores.
- log: slug, `at`, `status` (attempted, sent, verified, replied, completed), `outcome` (accepted, followed_up, replied_positive, replied_neutral, replied_negative, meeting_booked, opportunity_created, declined, withdrawn, opted_out, bounced), `exception`.

## 2. Metrics (definitions and formulas)
| Metric | Formula | Cadence |
|---|---|---|
| Verified sends | count of log lines with status `verified` | daily |
| Acceptance rate at day d | accepted within d days / sent at least d days ago, for d = 3, 7, 14 | per check |
| Reply rate | first replies / accepted | weekly |
| Meeting rate | meetings booked / accepted | weekly |
| Opportunity rate | qualified opportunities / meetings | monthly |
| Search yield | Tier A/B rows kept / rows seen, per method and string pattern | per run |
| QA first-pass rate | notes passing round 1 / drafted | per run |
| Backlog | pending invites; oldest age | weekly |
Always show n with each rate. Do not draw conclusions from cells with n under 10 (default); call them signals.

## 3. Cuts
By segment, tier, variant, search method (account-based vs keyword), geography, role level, day sent. One cut at a time first; then two-way cuts where n allows.
Compare variants only within the same segment and a similar send period.

## 4. Reports
- Weekly operator report: Objective / Completed / Results / Quality / Remaining / Next (`gtm-os/references/protocols/status-and-reporting.md`). Results are verified sends, accepted, replied, meetings; effort is not a result.
- Status words: identified, researched, qualified, drafted, QA-passed, approved, attempted, sent, verified, replied, completed. Accepted and meeting booked are `outcome` values, not statuses. Never report an attempt as a send.

## 5. Retro questions
1. Which segment and angle converted (with n)?
2. Which search strings and methods produced Tier A/B, and which failed?
3. Which QA failures repeated?
4. Did the backlog or limits change what we could do?
5. What do we stop, change, keep? Record each as a rule with evidence.
Update `references/` files through the learning loop; promote a correction to a standing rule on the second occurrence.

## 6. Tracker skeleton (`70_measurement/linkedin-prospecting__tracker.json`)
```json
{ "as_of": "YYYY-MM-DD", "sent": 0, "accepted": { "d3": {"n":0,"k":0}, "d7": {"n":0,"k":0}, "d14": {"n":0,"k":0} },
  "by_segment": [ { "segment": "", "variant": "", "sent": 0, "accepted": 0, "replied": 0, "meetings": 0 } ],
  "by_method": [ { "method": "account-based", "rows_seen": 0, "tier_ab": 0 } ],
  "backlog": { "pending": 0, "oldest_days": 0 }, "notes": [] }
```

## 7. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Rates from tiny cells | Over-reading | Show n; hold decisions until n is enough. |
| Attempts counted as sends | Missing verification | Count only `verified`. |
| Variant comparison across segments | Confounded | Compare within segment. |
