# RevOps stack selection and integration patterns

Provenance: tool-sprawl and integration problems from MCK-AG-025 and MCK-AU-010 (tools and systems questions 10 to 13); "consolidate after the target process is clear" from MCK-AU-010. Selection method, system-of-record rules and integration patterns are added.

Rules: process before tool. A tool is justified only by a documented need the current stack cannot meet at acceptable cost. Never recommend a vendor by habit; compare options on the client's stated needs, and verify current pricing, features and terms with `[WEB_SEARCH]` or vendor pages before quoting them `(re-verify before use)`. Never buy, upgrade, or connect without `[APPROVAL]`. Respect `gtm-os/references/protocols/platform-safety.md`.

## 1. Capability map (what a GTM stack must cover)

| Layer | Capability | Needed when | Lightweight option class | Scale option class |
|---|---|---|---|---|
| Record | CRM: accounts, contacts, opportunities, activities | Always | Spreadsheet or free-tier CRM | Full CRM with permissions and APIs |
| Capture | Forms, scheduling, chat, event capture | Inbound exists | Forms plus calendar links | Forms with routing and enrichment |
| Engage | Email and sequences, nurture, ads management | Outbound or nurture exists | Email platform | Marketing automation platform |
| Content and social | Planning, approvals, publishing | Content programme exists | Calendar sheet | Content ops and scheduling tool |
| Intelligence | Enrichment, intent, technographics, contact data | Prospecting at volume | Manual research plus a single enrichment source | Enrichment orchestration |
| Conversation | Call recording, notes, coaching | Sales team exists | Meeting notes | Conversation intelligence |
| Analytics | Warehouse, BI, attribution, experimentation | Reporting beyond one sheet | Sheet or BI free tier | Warehouse plus BI plus modelled data |
| Work management | Intake, tasks, approvals, SLAs | Team over 3 people | Shared board | Work management with forms and automation |
| Integration | Connectors, iPaaS, webhooks, reverse sync | More than 3 systems | Native integrations | Integration platform or custom code |
| Governance | Access, consent, audit logs, secrets | Always | Role lists, password manager | SSO, audit logs |
Add an AI-agent layer only through `automation-and-agents.md`.

## 2. Selection procedure (P7)
1. Inventory: every tool, owner, cost, seats, contract end date, usage (logins or records touched in the last 90 days), integrations, data held (personal data yes or no), overlap.
2. Needs: list needs from P1 and P8 as testable requirements, each with Must, Should, Could.
3. Map each need to the capability map; mark covered, partially covered, uncovered.
4. Decide per tool: KEEP, CONFIGURE (unused features meet the need), CONSOLIDATE (overlap), INTEGRATE, REPLACE, RETIRE, ADD. Order of preference is that sequence (configure before add).
5. For any ADD or REPLACE, score 3 or fewer candidates with the weights below and run a trial against 3 real scenarios (default).
6. Compute total cost of ownership over 12 and 36 months: licences, seats at plan size, implementation, integration build and maintenance hours, training, data migration, exit cost. Mark prices as quoted on a date and re-verify.
7. Write the decision memo (`gtm-templates/references/decision-memo.md`) with the rejected options and reasons.

Scoring weights (default; tune to the client): fit to Must requirements 30, integration and data access (API, export, webhooks) 20, total cost of ownership 15, usability and adoption likelihood 15, security, privacy and compliance 10, vendor viability and support 5, exit portability 5. Disqualify on any unmet Must or on data-residency, consent or security requirement the client cannot waive.

Right-sizing by team scale (defaults): up to about 5 people: one CRM, one email tool, one sheet-based dashboard; avoid platforms needing an admin. 5 to 20: add work management, enrichment, a BI layer, a named RevOps owner part-time. Above 20: dedicated RevOps, warehouse, change control, sandbox. Do not install next-tier tooling before the process exists.

## 3. System of record per object (decide once)

| Object | System of record | Writers | Readers | Notes |
|---|---|---|---|---|
| Account, contact | CRM | Forms, enrichment (append only), sales | All | Dedupe rule enforced here |
| Lead source and campaign | CRM (write-once fields) | Capture layer | Analytics | UTMs captured at first touch, never overwritten |
| Opportunity and revenue forecast | CRM | Sales | Analytics, finance | Stage history kept |
| Billing, revenue, churn | Billing or finance system | Finance | CRM (read-only mirror), analytics | Revenue basis defined once |
| Spend | Finance ledger | Finance | Analytics | Platform spend reconciles to it |
| Content calendar and assets | Content tool | Content team | Social, analytics | |
| Consent | Consent store or CRM field with timestamp | Capture layer | All sending tools | Sync to every sending tool |
| Metric definitions | `analytics-roi` metric dictionary | RevOps | All | |
Rule: one writer per field where possible; a second writer needs a precedence rule written down.

## 4. Integration patterns

| Pattern | Use when | Strengths | Risks | Required controls |
|---|---|---|---|---|
| Native connector | Both tools offer it and field mapping fits | Cheap, supported | Opaque mapping, limits | Document mapping; test on 20 records |
| Webhook or event to automation platform | Event-driven, low volume | Flexible, fast | Duplicates, silent failures | Idempotency key, retry with backoff, dead-letter queue, alert |
| Scheduled batch sync (ETL/ELT) | Analytics, warehouse, reconciliation | Auditable, cheap | Latency | Row counts in vs out, schema checks |
| Reverse sync (warehouse to CRM) | Scores, segments, computed fields | Single logic location | Overwrites | Write only to dedicated fields; log changes |
| Direct API code | Unsupported flow or heavy logic | Full control | Maintenance burden | Version control, tests, owner, secrets in a vault |
| Agent tool access (for example through a standard tool protocol) | AI agent reads or writes tools | Fast prototyping | Over-broad permissions, prompt injection from untrusted data | Least privilege, read-only by default, human gate on writes, log every call (see `automation-and-agents.md`) |
| Manual with checklist | Rare, high-judgement flows | Zero build | Human error | Runbook, owner |

Integration spec (one per flow):
```markdown
Flow: <name>   Owner: <role>   Systems: <A -> B>   Direction: one-way | two-way
Trigger: <event/schedule>   Objects and fields mapped: <table>   Precedence rule:
Volume (per day) and rate limits:   Idempotency/dedupe key:
Error handling: retry policy, dead-letter location, alert recipient, manual recovery step
Data: personal data fields, consent check, retention, region
Test: sample set, expected outputs, pass criteria   Rollback:
Monitoring: row-count reconciliation, freshness check, owner
```

## 5. Stack health checks (monthly; `[CODE]` where exports exist)
- Seats unused for 90 days; features paid but unused; overlapping tools.
- Integration failures in the last 30 days and their time to recover.
- Records created by each source vs expected volume (detects silent breaks).
- Field fill rates for the required core fields.
- Spend in tools vs the budget; contract renewals due in the next 90 days with notice dates.
- Access review: leavers removed; admin roles justified.

## 6. Consolidation sequence (from "process first")
Document the target process; remove duplicate data entry; designate system of record; migrate and map fields in a sandbox; run in parallel for one cycle (default 2 to 4 weeks); cut over; retire the old tool after export archive; update runbooks and onboarding; monitor errors for 30 days.

## 7. Failure modes
- Buying a platform to fix an ownership problem.
- Two tools both writing lifecycle stage.
- Syncing every field both ways.
- Integrations with no alerting, discovered when a report looks wrong.
- Trusting vendor claims or old pricing without checking.
- Giving an AI agent write access to the CRM without field-level limits.
- Lock-in: no export test before signing.
