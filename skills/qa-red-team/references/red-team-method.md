# Red-team method

How to attack a strategy, plan, model or decision so its failure modes are found before money, reputation or contacts are spent. Used in `qa-red-team` P5 and CONSULT mode. Version 1.0.0.

## 1. Rules
1. Attack the plan, not the people. Judge the artifact and its evidence only.
2. Steelman before attacking: state the strongest version of each claim first.
3. Never invent doubt a plan does not deserve. A claim that survives the attack is recorded as surviving.
4. Every risk names its evidence or the specific gap; "might not work" is not a finding.
5. End in actions: tests, kill criteria and a recommendation, never a list of worries.

## 2. Procedure
1. **State the bet.** In one sentence: what the plan claims will happen, for whom, by when, at what cost.
2. **Extract load-bearing claims.** List 3-7 claims (default) that, if false, break the plan. Typical ones: the segment has the pain; the segment can pay; the channel reaches them at the planned volume; the message converts; the team has capacity; the economics work; competitors will not respond in time; the measurement can detect success.
3. **Steelman each claim:** the best evidence and reasoning in its favor, from the artifact and its sources.
4. **Attack each claim** from the angles in §3 that apply. Use evidence: fetch sources where the artifact cites them (`qa-red-team/references/claim-verification.md`).
5. **Write for each claim:**
   - Fails if: the observable condition that would make it false.
   - Evidence to get this week: the specific data, source or conversation that would confirm or refute it.
   - Kill criterion: the threshold or observation at which the plan (or this part) stops or changes, stated before results arrive.
   - Cheapest test: the lowest-cost, fastest action that produces that evidence (desk research, 5 discovery calls, a 40-contact matched split, a landing-page smoke test, a pricing question in calls).
6. **Score and rank:** impact 1-5, likelihood the claim is wrong 1-5, cheapness to test 1-5 (5 = cheapest). Priority = impact x likelihood x cheapness. Rank by priority.
7. **Sort the risks:**
   - Real: evidence points to a meaningful chance of failure.
   - Overblown: commonly feared, but the evidence or the plan's design already handles it. Say why.
   - Unspoken: important risks the plan does not mention (capacity, compliance, platform dependence, measurement blind spots, founder time).
8. **Pre-mortem:** assume it is 90 days later and the plan failed. Write the three most likely reasons, each traced to a claim above or added as a new one.
9. **Recommend:** proceed; proceed with conditions (list them); pause pending the named tests; or stop. Name the decision owner and the date.

## 3. Attack angles
| Angle | Question |
|---|---|
| Evidence quality | Is the claim backed by primary evidence, or by vendor material, anecdotes or one interview? |
| Base rates | What usually happens to plans like this? Is the assumed rate grounded in the client's own data or only a target? |
| Causality | Does X actually cause Y, or do they merely co-occur? Is there a confounder (season, a one-off event)? |
| Customer | Would the named buyer agree they have this pain, own the budget and act now? |
| Competition and alternatives | What does the buyer do today instead, including nothing? How will competitors respond? |
| Channel and platform | Does the channel reach this audience at the planned volume within platform limits and free features? |
| Capacity | Who does the work each week, and is that time real? |
| Economics | Do price, cost to acquire and payback work with Inferred inputs at the low end of their ranges? |
| Timing | Why now? What if the trigger fades or the buying cycle is longer? |
| Compliance and reputation | Does any step risk law, platform terms or the brand? |
| Measurement | Can the planned metrics detect success or failure at the expected sample size and within the time box? |
| Dependencies | What single tool, person, partner or approval does the plan rely on? |

## 4. Scoring anchors
| Score | Impact | Likelihood wrong | Cheapness to test |
|---|---|---|---|
| 5 | Plan fails outright | Evidence points against it | Under a day, no cost |
| 4 | Main objective missed | Unsupported and doubtful | Under a week, no cost |
| 3 | Objective delayed or shrunk | Unsupported, plausible | A few weeks or small cost |
| 2 | Local setback | Some support | Weeks plus cost |
| 1 | Cosmetic | Well supported | Expensive or slow |

## 5. Red-team memo template
Path: `30_analysis/qa-red-team__red-team-<target-slug>.md`. The same content goes into the evaluation's `red_team` array.

```
# Red team: <artifact title> | <date> | evaluator: qa-red-team (independent: yes|no)
Bet: <one sentence>
Recommendation: proceed | proceed with conditions | pause | stop. Owner: <role>. Decide by: <date>.
Conditions or tests required: <numbered list>

## Load-bearing claims (ranked by priority)
| # | Claim | Steelman | Attack | Fails if | Evidence this week | Kill criterion | Cheapest test | I | L | C | Priority | Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Risks
Real: <list with evidence>
Overblown: <list with why>
Unspoken: <list>

## Pre-mortem (90 days)
1. <reason> -> claim #
2. <reason> -> claim #
3. <reason> -> claim #

## Surviving claims
<claims attacked that held, with the evidence>

## New assumptions to register
<A-ids proposed for 00_engagement/assumptions.md>
```

## 6. Failure modes of red teaming
| Symptom | Fix |
|---|---|
| Long list of generic risks | Keep only risks tied to a load-bearing claim with evidence or a named gap |
| Attacks without tests | Every claim needs a cheapest test and a kill criterion |
| Kill criteria set after results | State thresholds before the test runs; log them in `decisions.md` |
| Contrarian by default | Steelman first; record surviving claims |
| Rewrites the strategy | Recommend conditions and tests; the strategy owner rewrites |
