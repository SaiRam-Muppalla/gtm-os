# Proposals and pricing

Load in P6. The agent drafts; a human approves every price, discount and term before it reaches the prospect.

## Proposal principles
1. A proposal confirms what the buyer already agreed in conversation; it contains no surprises.
2. It speaks in the buyer's language: their problem, their success criteria, their timeline.
3. It is short: an executive summary the economic buyer can read in 3 minutes, then detail.
4. Every claim and number is sourced (prospect input, client price book, approved proof) or labelled an assumption with a range.

## Structure (use `gtm-templates/references/proposal.md`)
1. Executive summary: problem, impact in their numbers, recommended solution, outcome, investment range, next step.
2. Understanding of the situation: their words from discovery (quotes marked).
3. Objectives and success criteria (agreed).
4. Recommended solution and scope; what is in and out; assumptions; client responsibilities.
5. Plan, milestones and team.
6. Value case: the cost of the problem, the expected improvement as a range, with the calculation shown.
7. Options (default 2 or 3): good, better, best, each with scope differences, not just price differences.
8. Investment and commercial terms (marked `PENDING HUMAN APPROVAL`).
9. Risks and mitigations.
10. Proof: approved references and relevant work only (placeholders if none).
11. Mutual action plan and decision timeline.
12. Terms, validity period, next step with date.

## Value-based pricing (see `gtm-frameworks/references/value-based-pricing.md`)
1. Quantify the value to the buyer: from the buyer's own inputs (time, cost, revenue, risk). Show the arithmetic with [CODE]. Use conservative, base and optimistic cases; present the conservative one to the buyer.
2. Establish the reference alternatives: doing nothing, in-house, competitors, cheaper options; price relative to differentiated value.
3. Set the price corridor: floor (cost plus minimum margin plus risk), target (a share of conservative value), ceiling (willingness to pay, capped by the value case).
4. Choose a pricing metric aligned to value (per outcome, per seat, per project, per period) and keep it simple.
5. Package options so the middle option is the recommended one; keep options comparable.
6. Leave room for negotiation within authority; record the walk-away point (human only).
The agent drafts corridors and options for the human; it does not decide price.

## Pricing guardrails (non-negotiable)
- The agent never states, hints or commits price, discount, payment terms, SLAs, warranties, exclusivity, IP terms, liability or timelines to a prospect without recorded human approval.
- Quotes carry a validity date and a reference to the approval id.
- Discounts only against a trade; maximum discount authority per approver is set by the client; anything beyond escalates.
- No retroactive price changes, hidden fees or misleading anchors; show total cost.
- No invented competitor prices; use only public information with source and date.
- If the client has not provided a price book, the agent proposes a structure with `[PLACEHOLDER]` values and asks.
- Tax, currency and regional compliance (for example invoicing rules) are confirmed by the client's finance owner.

## Negotiation guardrails
1. Prepare: priorities for both sides, BATNA for both, concessions list ranked by cost to us and value to them, and the walk-away point (human decision).
2. Sequence: understand their interests first; trade in packages; concede last on price; keep concessions small and decreasing.
3. Never negotiate against yourself; never accept a deadline without checking it.
4. Anything involving legal terms goes to the client's legal reviewer.
5. Record every concession and what it bought.
6. If the buyer asks for something outside policy, say you will take it to the approver; do not improvise.

## Review checklist before approval
- [ ] Buyer's success criteria and decision process reflected.
- [ ] Value calculation reproduced in a test run, inputs sourced.
- [ ] Price and terms inside authority or escalated.
- [ ] Scope boundaries and assumptions explicit.
- [ ] Proof items approved.
- [ ] No claims that cannot be delivered.
- [ ] Next step and date present.
- [ ] Approver named; approval id attached.

## After sending
Log "proposal sent" with version and date; set a follow-up with the champion in 2 working days (default); update the MAP; track changes and objections; keep a version history; never overwrite a sent version.
