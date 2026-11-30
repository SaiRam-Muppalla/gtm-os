# Dedupe and hygiene

Load in P5 and P7. Never contact the same person twice by accident, never contact someone who opted out, and keep records trustworthy.

## Matching keys
| Entity | Primary key | Secondary keys | Normalisation |
|---|---|---|---|
| Account | Registered domain (lowercase, strip `www`, subdomain, trailing slash) | Legal name plus country; registry number; parent relation | Remove legal suffixes (Ltd, Inc, LLC, Pvt) for fuzzy match; map brand to legal entity |
| Person | Business email (lowercase) or public profile slug | Full name plus account plus role; name plus domain | Strip honorifics and diacritics for matching; keep the original for display |
| Signal | Source URL plus event type | Account plus event type plus event date | One event equals one signal |

## Procedure
1. Normalise with [CODE]; keep original strings in `raw_name`.
2. Exact-key match first; then fuzzy match (token similarity at or above 0.9 on names with the same domain or same account, default). Fuzzy pairs below 0.9 but above 0.75 go to a human review list; never auto-merge them.
3. Check against: CRM accounts and contacts, open opportunities, customers, prior outreach logs (`60_execution/*outreach*.jsonl`), suppression and do-not-contact list, the other lists in this engagement.
4. Resolve groups: subsidiaries roll up to a parent for sequencing (one organization thread policy) but keep their own records.
5. Merge rule: keep the record with the most recent verified data; union signals; keep every source URL; record `merged_from` ids; never delete provenance.
6. Output a dedupe report: counts by type of match, merges, review queue, blocks.

## Suppression
- Maintain `suppression` per engagement: opted-out, replied "no", bounced hard, complained, legal hold, client exclusion.
- Match suppression on email, domain (if the client states a domain-wide exclusion) and person key.
- Opt-outs are permanent until the person opts back in, and they are honored across all channels and campaigns of the same sender. Apply within the legal deadline in `outbound-sequences/references/compliance.md` and no later than the default of 2 working days internally.
- Never re-add a suppressed contact via a fresh enrichment pass; run the suppression match after every import.

## Hygiene rules
| Rule | Default |
|---|---|
| Role verification | Re-check within 30 days before a send; flag records older than 90 days |
| Email validity | Verify syntax and mail-server existence with a permitted tool; never send to unverified guessed addresses at scale; role accounts (info@, sales@) excluded from personalised sequences unless the account is Tier C and the channel is lawful |
| Catch-all domains | Treat as risky; verify manually or send in small test batches only |
| Hard bounce | Suppress immediately |
| Soft bounce | Retry once after 2 days then suppress |
| Duplicate suppression window | No contact within 90 days of the last touch unless a reply is pending |
| Name quality | Never send with a name that is a placeholder or a title-case failure; check "John Smith" style placeholders |
| Provenance | Every person has `source_url`, `read_date`, `purpose`, `contact_basis` |
| Retention | Delete or anonymise personal data for prospects never engaged after 12 months (default; follow the client's policy and law) |
| Data subject requests | Support access, correction, erasure and objection requests; route to the client's privacy contact within 1 working day |

## Decay and re-scoring
Run weekly: expire signals past window, re-score, move accounts between tiers, remove records failing verification, append changes to `60_execution/account-research-prospecting__activity.jsonl`.

## Record conformance
Emit records that validate against `gtm-os/references/schemas/account.schema.json` and `prospect.schema.json`. If a needed field does not exist in the schema, store it under the schema's extension field if present; otherwise report the gap to the core lane instead of inventing a top-level field.

Minimum fields to populate (names follow the schemas; the schemas are authoritative):
- Account: id (slug), name, domain, segment, geography, size band, tier, fit score and components, intent score and components, signals[], sources[], status, data_as_of.
- Prospect: id, account id, name, role, function, role-in-deal, source URL, evidence, confidence, jurisdiction, contact basis, channels permitted, suppression flag, status, data_as_of.

## Dedupe report format
```
Input records: n | Exact duplicates merged: n | Fuzzy merged (reviewed): n | In review queue: n
Blocked by suppression: n | Blocked as existing customer/opportunity: n | Blocked by prior contact window: n
Net releasable: n | Checked against: CRM export date, outreach log date, suppression list date
```
