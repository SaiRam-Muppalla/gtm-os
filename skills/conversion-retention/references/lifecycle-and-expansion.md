# Onboarding, churn, lifecycle triggers, expansion

Load at P4-P8. Source logic kept: lifecycle stages with objective, trigger, channel, theme, metric; behaviour over calendar; transition and escalation logic; upsell only on usage signals; stage-level metrics. Upgraded with activation analysis, churn diagnosis, NRR and message drafting rules. Illustrative figures are fictional; use only the client's own data.

## A. Activation and onboarding
**Define activation:** the smallest observable behaviour set that predicts retained use and is within onboarding's control.
1. Candidate actions: list 5-10 first-period behaviours (invite a teammate, connect a data source, complete a first task, first purchase of a second item, first successful result).
2. Compute with `[CODE]`: for each candidate, retention at the client's retention checkpoint for users who did it within N days vs did not; sample sizes and interval; require at least 30 users in the smaller group.
3. Select by: clear gap, plausible mechanism, actionable. Mark as correlational until a test (nudge group vs holdout) shows movement in retention.
4. Metrics: activation rate (activated / signups in cohort), time to first value (median and spread), step completion, stuck rate (entered step, no progress after the client-set wait).
**Onboarding design principles (apply with evidence):** reduce steps before first value; defaults and templates; show progress; ask for information only when needed; first-run empty states that teach; human help for high-value accounts; messages triggered by stuck points; honest expectations matching what sales and marketing promised (check the expectation gap with `positioning-messaging`).
**Stuck-user triggers (examples to adapt):** no activation event by the client-set day; setup abandoned at a named step; error encountered twice; invited users not joined; integration failed.

## B. Churn diagnosis
**Data to request:** customer start and end dates, plan, price, source, segment, tenure, usage events, support contacts, payment failures, cancellation reasons and notes, renewal dates.
**Steps:** 1) split voluntary vs involuntary; 2) survival and hazard by tenure and milestone; 3) cohort comparison by source and offer; 4) reason taxonomy coded from real cases (counts and n); 5) leading indicators and a rules-based health score validated on history; 6) root-cause analysis on top reasons; 7) intervention list ranked by revenue at risk x tractability.
**Reason taxonomy (code each case once, with evidence quote reference):** never activated or poor onboarding; missing capability; value vs price; competitor switch; budget or business change; champion left; service or support failure; reliability; billing failure (involuntary); temporary need ended.
**Involuntary churn levers:** payment retry logic, card-expiry notices, update-payment flows, dunning messages with plain language and a direct update link, backup payment methods, grace periods per the client's policy. Measure recovered share of failed payments.
**Leading indicators (validate before use):** activation missed; usage trend down for the client-defined consecutive periods; seats or workspaces unused; key-feature non-adoption; support escalation; negative survey; champion change; payment failure; contract approaching renewal without engagement.
```python
# Cohort retention table: rows = signup month, cols = months since signup
import pandas as pd
def cohort_retention(df, id_col, start_col, active_col):
    df = df.copy()
    df["cohort"] = df[start_col].dt.to_period("M")
    df["age"] = (df[active_col].dt.to_period("M") - df["cohort"]).apply(lambda x: x.n)
    t = df.groupby(["cohort", "age"])[id_col].nunique().unstack(fill_value=0)
    return t.div(t[0], axis=0)   # share of the cohort active at each age
```
**Save and win-back:** pause or downgrade options before cancel when the reason fits; offers only with `[APPROVAL]`; save offers must not train customers to threaten to leave; track post-save retention not only saves. Win-back: wait for a meaningful trigger (new capability matching their stated reason), segment by reason, suppress recent complainers, limit attempts.

## C. Lifecycle triggers catalogue
| Stage | Entry event | Typical triggers (adapt) | Exit event | Metric |
|---|---|---|---|---|
| Onboard | Account created or first purchase | Welcome; first-step prompt; stuck at step; invite teammates | Activation event | Activation rate; time to first value |
| Activate to habit | Activation | Tip tied to the next valuable action; usage milestone recognition | Sustained use (client-defined) | Weekly active share of cohort |
| Habit | Sustained use | Feature discovery based on unused but relevant features; product updates relevant to their usage | Renewal window or usage drop | Feature adoption; retention |
| Expand | Usage signal (limit, saturation, adoption) | In-product prompt; success check-in; tailored plan comparison | Upgrade or decline | Expansion rate; opt-out rate |
| Renew | Window opens (client-defined days before term end) | Value recap from the account's real usage; renewal logistics; stakeholder alignment prompt | Renewed or lapsed | Renewal rate |
| At-risk | Risk rule fires | Human check-in; targeted help; different sender or channel; offer only if approved | Recovered or churned | Recovery rate |
| Win-back | Lapsed plus trigger | New capability or relevant news; simple reactivation path | Reactivated | Reactivation rate |
| Advocate | Satisfaction or success milestone | Review or referral request after a success moment, never during an open issue | Review, referral or story | Referral and review counts |

Transitions: define exact events and thresholds for moving between stages, one primary stage at a time per user, with priority rules when triggers collide (support issue pauses marketing; at-risk outranks expansion).

## D. Message drafting rules (EXECUTE)
- One purpose, one CTA, plain language, specific to the trigger ("you invited zero teammates" only if the data says so; never assert facts you cannot verify at send time).
- Subject: describes the content; no deception, no fake "Re:" or urgency. Preview text adds information.
- Personalisation only from data the customer provided or generated in the product; fall back gracefully when a field is empty.
- Include: sender identity, physical or legal footer as required, an unsubscribe or preference path, and consent basis recorded; verify applicable law per region with counsel.
- Send-time: client timezone logic; quiet hours; frequency cap; suppression for open support issues, recent contact, recent conversion, unsubscribed.
- Draft template per message:
```markdown
ID: LC-<stage>-<nn>   Stage:   Trigger (rule):   Audience/suppression:   Channel:
Subject / title:   Preview:   Body (plain text first):   CTA and link (UTM):   Fallback if data missing:
Success metric:   Test plan:   Status: drafted
```
- Measure incrementality with a holdout; open and click rates are diagnostics, not outcomes; Apple Mail privacy features inflate opens, so do not use opens as a primary metric.

## E. Expansion and net revenue retention
Components per period (start-of-period cohort): starting revenue, expansion (upsell, cross-sell, price increases applied), contraction (downgrades), churn (lost accounts). Formulas in `kpis.md`.
**Expansion model:** value metric growth (seats, usage, locations, modules) → natural expansion; add-ons; plan upgrade on limit; cross-sell on adjacent use cases evidenced by behaviour.
**Signals:** limit hits, seat saturation, feature adoption beyond plan, team growth, integration adoption, executive engagement, positive outcome milestones. Validate each signal by comparing historical expansion rate for accounts with vs without it.
**Plays:** in-product prompt at the moment of limit; success check-in at a milestone; business review for larger accounts; customer story request after a verified outcome (consent).
**Guardrails:** complaint and unsubscribe rate, downgrade within the client-set days after expansion, support contacts, NPS or CSAT trend. Pause the play when a guardrail breaches.
**Pricing:** price changes are `gtm-strategy` and client decisions; this skill measures effect on conversion and retention and requires approval.

## F. Health-score method
1. Start with 3-6 transparent rules from validated leading indicators; weights set by backtest.
2. Backtest on past cohorts: for accounts that scored high-risk at time T, compare actual churn within the client-set horizon with the others; report precision and recall with counts.
3. Use only when the signal beats a naive baseline (for example "no login in a period"); otherwise keep simple rules.
4. Review monthly; retire dead indicators.
