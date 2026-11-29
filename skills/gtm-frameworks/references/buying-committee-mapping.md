---
id: buying-committee-mapping
title: Buying committee mapping
kind: framework
use_when: "Identify who is involved in a B2B purchase decision, their roles, stances and influence, and plan multi-threaded engagement."
inputs: [account-brief, public-people-sources, offer, opportunity-notes]
outputs: [committee-map, engagement-plan, coverage-gaps]
related: [meddpicc, icp-fit-scoring, account-research-prospecting, sales-execution, buyer-persona]
notion_ids: []
---

# Buying committee mapping

## Purpose
Show who decides, who influences, who blocks and who uses the offer, with evidence, so that outreach and sales engage the right people in the right order and the deal is not single-threaded.

## When not to use
- Individual consumer or very small purchases with one decider.
- Without a lawful basis to process the personal data involved; keep records to business roles.
- To profile private individuals beyond business role.

## Inputs
Account brief; organization structure from public sources; opportunity notes; the offer and its impact areas.

## Procedure
1. **Define the purchase and its impact zones:** which functions use, pay for, secure, implement, approve or are affected.
2. **List roles to cover** (default set): Economic buyer, Champion candidate, Technical or functional evaluator, End user lead, Influencer or advisor, Procurement or legal or finance, Security or compliance, Executive sponsor, Potential blocker (incumbent owner, rival initiative).
3. **Find people** by function and seniority from public sources (`account-research-prospecting/references/enrichment-sources.md`); record name, title, function, role in deal, evidence URL and date, confidence.
4. **Assess each person** (hypotheses until confirmed): interest in the problem (high, medium, low), power (decision, veto, influence, none), stance (champion, supporter, neutral, skeptic, blocker), what they care about (their metric), preferred channel, and lawful channels.
5. **Draw relations:** reporting lines, cross-functional ties, past vendor relationships (public only).
6. **Compute coverage:** required roles with a named person versus total; identify gaps.
7. **Plan multi-threading:** order of contact, message angle per role (business outcome for the economic buyer; capability and risk for evaluators; workload and ease for users; compliance for legal); choose the first thread (the person with the problem), the second thread (adjacent function), and the executive path.
8. **Maintain:** update after every meeting; flag role changes; re-verify within 90 days.

## Output schema
```json
{"account_id":"","committee":[{"person_id":"","name":"","title":"","function":"","role_in_deal":"economic_buyer|champion|technical_buyer|evaluator|user|influencer|procurement_legal|security_compliance|executive_sponsor|blocker|gatekeeper|unknown","committee":{"power":"decision|veto|influence|none|unknown","interest":"high|medium|low|unknown","stance":"champion|supporter|neutral|skeptic|blocker|unknown","cares_about":""},"channel_allowed":["email"],"evidence":[{"url":"","retrieved_at":"","label":"Proven|Inferred|Unknown"}],"next_action":""}],"coverage":{"roles_required":0,"roles_named":0,"gaps":[]},"engagement_plan":[{"step":1,"person_id":"","angle":"","owner":"","date":""}]}
```
Records conform to `gtm-os/references/schemas/prospect.schema.json` for person fields.

## Interpretation rules
- Default minimum coverage: Tier 1 at least 4 roles across 3 functions; Tier 2 at least 2 roles; Tier 3 one role.
- An economic buyer is the person who can release budget and whose "no" cannot be overridden; it is not necessarily the highest title.
- A champion needs access and a personal win; a friendly contact is not a champion.
- Do not label people blockers on guesses; use "unknown" and plan discovery.
- Respect privacy: only business-role information; no family, health, politics, or private social content.

## Failure modes
| Failure | Cause | Fix |
|---|---|---|
| Only one contact | Convenience | Plan a second thread; ask the champion for introductions |
| Titles mistaken for roles | Org chart assumption | Confirm in discovery |
| Stale data | No re-verification | Re-check within 90 days |
| Over-research of individuals | Scope creep | Limit to business role evidence |
| Outreach to a blocker first | No stance data | Start with the person with the problem; avoid threatening incumbents |

## AI execution prompt
```
You are the prospector. Input: account brief and public sources. Build the buying-committee map for the offer: list required roles, find candidate people from the cited sources only, record title, function, deal role, power, stance (unknown if not evidenced), and the evidence URL and date for each. Compute coverage versus the minimum for the account tier. Propose a multi-thread plan with the angle per role. Mark every inference as Inferred. Output JSON per schema and a short gap list. Do not guess names, titles or emails.
```
