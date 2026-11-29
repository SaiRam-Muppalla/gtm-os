# Closing and handoff

Load in P7 and P8. Design principle: AI does the preparation, nurturing and scheduling; a human runs the final closing meeting. The agent never presents itself as the closer.

## Mutual action plan (MAP)
Use `gtm-templates/references/mutual-action-plan.md`. Build backwards from the buyer's target decision or go-live date.
Rules:
1. Co-create it with the champion; it is a shared document, not a seller checklist.
2. Each step: description, owner (buyer or seller), due date, dependency, completion test.
3. Include the buyer's internal steps: stakeholder alignment, budget approval, security review, legal review, procurement, signature.
4. Include the economic buyer's meeting as an explicit step with a date.
5. Review in every call; mark progress; slippage over 3 working days triggers a check-in and a forecast review.
6. Do not send until a human approves.

## Closing path
1. Confirm success criteria met (evidence from demo or pilot).
2. Confirm the decision process and date with the economic buyer's own words (not only the champion's).
3. Confirm commercial acceptance in principle before paper starts.
4. Start the paper process in parallel with the final conversations where possible.
5. Resolve open risks with named owners.
6. Hold the closing meeting (human): confirm value, handle final concerns, agree on signature date and onboarding start.
7. After signature: handoff to onboarding (`conversion-retention`).

## Handoff package for the human closer (`60_execution/sales-execution__handoff__<slug>.md`)
```
1. Deal snapshot: account, stage, amount (type), close date and source, owner
2. Why now: signal and trigger, with source and date
3. Buyer problem in their words (quotes) and impact numbers (with sources)
4. Buying committee: names, roles, role in deal, stance (champion, supporter, neutral, blocker), last contact, evidence
5. MEDDPICC scorecard with evidence and gaps and actions
6. Timeline: first touch, calls, demo, proposal, MAP dates
7. Objections raised and responses; open objections
8. Proposal and pricing: approved range, authority limits, concessions available and what to trade
9. Competition and battlecard link
10. Risks (ranked) and mitigations
11. Mutual action plan and the status of each step
12. Recommended agenda and questions for the closing meeting; target outcome
13. What the agent has NOT done or promised (no price, terms or commitments shared except as listed)
14. Documents: links to notes, proposal versions, MAP, emails
15. Approvals needed from the human and from the client's finance or legal
```
Hand off at least one working day before the meeting (default). The human confirms receipt and may request changes.

## Before the closing meeting (agent tasks)
Re-verify roles and attendees; refresh public news about the account; confirm no new signals (layoffs, leadership change); prepare a one-page brief; prepare answers to likely objections; confirm logistics; ensure the proposal version is current.

## After the meeting (agent tasks, from the human's notes)
Update stage and amount only on the human's report; record decisions, commitments, new risks; draft the follow-up email (human approves); update the MAP; update forecast; if lost, record the reason code and nurture or suppress as instructed.

## Closed-won handoff to onboarding
Contract summary (as provided), success criteria, stakeholders, promised outcomes, dates, special terms, risks, expectations set during sales. Pass to `conversion-retention`. Never pass unverified promises.

## Closed-lost learning
Within 5 working days (default) record the reason, the evidence, competitor, the stage lost, and the lesson; feed `outbound-sequences` (copy), `account-research-prospecting` (fit and signals) and the objection library. Re-engage only per the stated timing and the suppression rules.
