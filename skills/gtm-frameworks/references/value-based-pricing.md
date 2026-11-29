---
id: value-based-pricing
title: Value-based pricing
kind: framework
use_when: "Set or defend a deal-level price from the value delivered to the buyer rather than from cost or competitor price alone, within guardrails that require human approval."
inputs: [buyer-metrics, discovery-notes, cost-and-margin-floor, reference-alternatives, price-book]
outputs: [value-case, price-corridor, option-set, negotiation-plan]
related: [meddpicc, proposal, mutual-action-plan, sales-execution, pricing-strategy]
notion_ids: []
---

# Value-based pricing

## Purpose
Anchor the price on the buyer's quantified outcome, show the arithmetic, and offer options that let the buyer choose scope and risk. The agent builds the value case and the corridor; a human approves every price, discount and term.

## When not to use
- Without buyer inputs or a defensible value logic (use cost-plus or market-based pricing and say so).
- To invent ROI figures; no value case without sourced inputs or labelled assumptions.
- For list-price architecture of the whole product line (use `positioning-messaging` and the `pricing-strategy` skill).

## Inputs
Buyer-stated baseline and target metrics; volumes and costs from discovery; the client's cost, margin floor and discount authority; alternatives (do nothing, in-house, competitors); the client's price book.

## Procedure
1. **Identify value drivers** from discovery: revenue gain, cost reduction, risk avoided, time saved, capacity unlocked, compliance achieved. Use the buyer's own metrics.
2. **Quantify with ranges:** for each driver, compute conservative, base and optimistic values with [CODE]; show formulas, inputs, sources and which are buyer-supplied versus assumed.
3. **Net the value:** subtract buyer's one-time and ongoing costs of adopting (their time, other spend, change effort). Present net value, payback period and the sensitivity to the key assumption.
4. **Define reference alternatives:** the best alternative the buyer has (do nothing, build, competitor). Differentiated value is the net value above that alternative.
5. **Set the price corridor** (human approves):
   - Floor: cost to serve plus minimum margin plus risk buffer.
   - Target: a defined share of the conservative differentiated value (the client sets the share; a common starting range is a minority share so the buyer keeps most of the benefit; state it as a choice, not a fact).
   - Ceiling: the lower of buyer willingness to pay (if known) and the base-case differentiated value.
6. **Choose the pricing metric:** the unit that scales with value (per project, per outcome, per participant, per seat, per period). Keep it simple and predictable for the buyer.
7. **Build options (2 or 3):** vary scope, service level, term and risk-sharing; make the recommended option the one that best fits the stated success criteria. Avoid decoy tricks that mislead.
8. **Plan concessions:** list what can be traded (term length, payment timing, scope, volume commitment, reference permission if client wants it) and what each is worth; set the walk-away point (human).
9. **Check and approve:** QA verifies the arithmetic and sources; the approver signs; attach the approval id to the proposal.

## Output schema
```json
{"opp_id":"","value_drivers":[{"driver":"","formula":"","inputs":[{"name":"","value":0,"unit":"","source":"buyer|assumption|public","ref":""}],"conservative":0,"base":0,"optimistic":0}],"net_value":{"conservative":0,"base":0,"optimistic":0},"payback_months":0,"reference_alternative":"","price_corridor":{"floor":0,"target":0,"ceiling":0,"currency":"","status":"drafted"},"options":[{"name":"","scope":"","price":0,"terms":"","rationale":""}],"concessions":[{"give":"","get":"","value":""}],"approval":{"approver":"","id":"","date":""}}
```

## Interpretation rules
- Present only the conservative case to the buyer as the commitment basis; show base and optimistic as upside with assumptions marked.
- Never present assumed numbers as the buyer's; label the source of every input.
- Discount only against a trade; escalate beyond authority.
- If the value case does not exceed the price by a clear margin for the buyer, do not push; revisit scope or disqualify.
- Currency, tax and invoicing rules are confirmed by the client's finance owner.

## Failure modes
| Failure | Cause | Fix |
|---|---|---|
| ROI invented | Missing inputs | Return to discovery; ranges; assumptions labelled |
| Price anchored on cost | Convenience | Rebuild from buyer value and alternatives |
| One price only | No options | Provide 2 or 3 scoped options |
| Discount without trade | Pressure | Use concession plan; escalate |
| Spurious precision | Over-modelling | Round; show ranges and sensitivity |
| Agent quotes price early | Missing guardrail | Hold price until approval attached |

## AI execution prompt
```
You are the pricing analyst. Input: discovery notes (tagged), the client's price book and floor, alternatives. Build a value model: list value drivers with formulas and inputs, each input labelled buyer, public or assumption with source; compute conservative, base and optimistic values with code; net out buyer costs; compute payback and one sensitivity. Propose a price corridor and 2-3 options within the floor and authority supplied. Mark every price PENDING HUMAN APPROVAL. Output JSON per schema plus a one-page buyer-facing summary using only conservative numbers. Do not invent inputs; list questions to obtain missing ones.
```
