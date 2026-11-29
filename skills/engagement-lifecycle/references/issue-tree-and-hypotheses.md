# Issue trees and hypotheses (Phase 1)

Load in Phase 1 before any analysis starts. The goal is to test a small number of decision-relevant hypotheses, not to research everything. Framework detail lives in `gtm-frameworks/references/issue-trees.md`, `gtm-frameworks/references/mece.md` and `gtm-frameworks/references/hypothesis-driven.md`; this file is the engagement procedure.

## 1. The key question
Formula: "What must <client> do to move <primary metric> from <baseline> to <target> by <date>, within <constraints>?"

Checks (all must pass):
- It names one decision-relevant outcome, not an activity ("grow qualified pipeline", not "post more").
- It is measurable and dated, with the charter's metric and target.
- It is bounded by the charter's constraints.
- The approver would recognize it as their problem. If unsure, put it in the question round as question 1.

## 2. Pick the tree type

| Situation | Tree type | Top split |
|---|---|---|
| The client has funnel or revenue data | Driver tree (diagnostic, "why") | The revenue equation, for example new revenue = qualified opportunities × win rate × average deal size; then each factor by segment, channel or stage |
| Little data, a clear goal | Solution tree ("how") | The ways to reach the goal, for example win more in the current segment / enter an adjacent segment / raise value per customer / retain more |
| The symptom is organizational ("things keep breaking") | Process tree | Intake → production → approval → release → measurement, or the 7S elements (`gtm-frameworks/references/seven-s.md`) |
| The client cannot say what is wrong | Department tree | The 10 GTM departments, scored by `gtm-diagnostic` |

Driver trees come first whenever numbers exist: they localize the problem with the client's own data before any opinion forms.

## 3. Build the tree
1. Put the key question at the root.
2. Split each node into 2–5 children (default). Every split uses one logic only (by stage, by segment, by lever). Never mix logics at one level.
3. MECE tests at each split:
   - Mutually exclusive: can any item sit under two siblings? If yes, redraw the boundary.
   - Collectively exhaustive: do the children add up to the parent (for a driver tree, mathematically)? If not, add the missing child. An "other" child is allowed only if it is expected to be small and you say why.
4. Depth: 3 levels (default). Stop splitting when a leaf maps to one analysis that can be done in 2 working days or less.
5. Write the tree as an indented list with node IDs (1, 1.1, 1.1.1) so hypotheses and analyses can cite them.

## 4. Prune before you analyze
Score each level-2 branch from 1 to 3 on three criteria and keep the top branches (default: keep branches with a total of 7 or more, and never more than 5):
- Impact: if this branch were the problem, how much of the gap would it explain?
- Uncertainty: how unsure are we? (Certain branches need no analysis.)
- Tractability: can the client act on it inside the horizon?

Record pruned branches and why in the issue-tree file. They come back only if new evidence points at them.

## 5. Write the hypotheses (3–7)

Format: "H<n> (node <id>): We believe <specific claim about cause or opportunity>, because <initial evidence>. True if <observable result>. False if <falsifier>."

Each hypothesis must pass all of:
- [ ] Specific: names a segment, stage, channel, message or practice.
- [ ] Testable inside the horizon with data the client has or can get.
- [ ] Falsifiable: the falsifier is written and the threshold is set before seeing data.
- [ ] Decision-relevant: if true, the recommendation changes.
- [ ] One sentence for the claim; no "and".

Set rules:
- At least one hypothesis would change the recommended option if it were true.
- At least one is contrarian: it would contradict what the client believes about their own business. It guards against confirmation bias.
- No two hypotheses test the same thing.
- If there are more than 7 candidates, rank by impact × uncertainty and park the rest.

Record each in the tracker (`gtm-templates/references/hypothesis-tracker.md`) with its prior confidence (High, Medium or Low).

## 6. Analysis plan per hypothesis

| Field | Rule |
|---|---|
| Analysis | The single analysis that tests it (for example "stage conversion by source, last 4 quarters"). |
| Data and source | Named data item from the data request, or research, with access route. |
| Skill and framework | The repo skill and framework that runs it (`engagement-lifecycle/references/workstream-routing.md` §3). |
| Owner role | One agent role from `agents/`. |
| Time box | Default 2 working days. Overrun: return a partial result and a decision request. |
| Threshold | The value or pattern that makes it true, written before the analysis runs. |

## 7. Verdict rules

| Verdict | When | Label |
|---|---|---|
| Supported | Evidence meets the pre-set threshold | Proven if client data or verified source; Inferred if a pattern from partial data |
| Refuted | Evidence meets the falsifier | Proven or Inferred, as above |
| Inconclusive | Data insufficient or mixed | Unknown; decide: get named data within one more time box, or park with a labeled assumption |
| Parked | Deprioritized or not testable in the horizon | Unknown; record why |

Rules:
1. Never move a threshold after seeing the data. If a threshold was wrong, log the change and the reason in `00_engagement/decisions.md` and show both results.
2. A refuted hypothesis is a result, not a failure. Report it in the diagnosis memo.
3. Every verdict cites evidence references (file paths, URLs with dates, data cuts).
4. A sub-agent's "supported" is not a verdict until the engagement lead has checked its actual output (`gtm-os/references/protocols/evidence-and-claims.md`).

## 8. GTM hypothesis bank (starting points to adapt, never conclusions)

| Symptom | Candidate hypotheses | Fastest test | Skill |
|---|---|---|---|
| Pipeline below target | Too few ICP-fit accounts reached; reached accounts do not engage (message or offer); engagement does not convert to meetings (CTA, handoff speed); channel mix favors capture with no demand creation | Funnel by stage and source; ICP-fit share of reached accounts; speed-to-lead | `demand-generation`, `analytics-roi`, `customer-research` |
| Win rate falling | Deals outside the ICP; no champion or economic buyer engaged; losing to one competitor on one criterion; discovery skips pain quantification | Win/loss by ICP fit and competitor; qualification coverage on lost deals | `sales-execution`, `positioning-messaging`, `market-intelligence` |
| Long sales cycles | Buying committee larger than engaged; no mutual action plan; procurement or security late in the cycle | Stage dwell time; stakeholders engaged per won versus lost deal | `sales-execution` |
| CAC up, payback long | Spend concentrated in saturated channels; costs mis-attributed; conversion fell, not cost per click | Fully loaded CAC by channel; stage conversion trend; reconciliation of spend | `analytics-roi`, `campaigns-launches` |
| Churn or low expansion | Poor-fit customers acquired; onboarding does not reach first value; no usage-based triggers | Retention by acquisition source and ICP fit; time to first value | `conversion-retention`, `customer-research` |
| Launch underperformed | Wrong audience; claim not differentiated; too few touches; no sales follow-through | Reach versus ICP; message recall in calls; follow-up coverage | `campaigns-launches`, `positioning-messaging` |
| LinkedIn content flat | Audience too narrow; repetitive template; no reason to share; profile and topics misaligned | Past-post analysis by format, topic, day and audience | `linkedin-content-engine`, `linkedin-presence` |
| Outbound low replies | List off-ICP; no trigger or relevance; ask too heavy; deliverability issues | Reply rate by tier and segment; bounce and spam signals; message QA scores | `outbound-sequences`, `account-research-prospecting` |
| Ops breaking at scale | No single intake; unclear ownership; tool sprawl; recurring issue never root-caused | Trace 10 recent requests end to end; count recurring incidents | `gtm-operations` |

## 9. Anti-patterns

| Pattern | Fix |
|---|---|
| Boiling the ocean: 20 analyses, no hypotheses | Prune (§4); 3–7 hypotheses only. |
| Hypotheses that cannot fail ("better messaging will help") | Write the falsifier and threshold first. |
| Thresholds set after the data | Rule §7.1; log any change. |
| Only testing what the client believes | Add the contrarian hypothesis. |
| Tree mixes stages and segments at one level | One logic per split. |
| Analysis outputs with no verdict | Every analysis ends in a verdict row in the tracker. |

## 10. Worked example (Illustrative; fictional company "Corran Fleet", fleet-maintenance software)
Key question: "What must Corran Fleet do to raise qualified pipeline from <baseline> to <target> per quarter by <date>, with no added headcount?"

Driver tree (excerpt):
```
1 Qualified pipeline
  1.1 Accounts engaged (ICP-fit accounts reached × engagement rate)
  1.2 Meetings from engagement (meeting rate × show rate)
  1.3 Qualified from meetings (qualification rate)
```
H1 (node 1.1): We believe fewer than half of the accounts reached match the ICP, because the list was bought by industry code only. True if the ICP-fit share of last quarter's reached accounts is below 0.5. False if it is 0.7 or above.
H2 (node 1.3, contrarian): We believe meetings are not the bottleneck; qualification is, because the team reports "lots of meetings, few real deals". True if meeting volume met target while the qualification rate fell. False if meeting volume missed target.
All thresholds above are fictional and for illustration only.
