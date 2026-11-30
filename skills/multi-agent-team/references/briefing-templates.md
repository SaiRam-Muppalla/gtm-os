# Briefing templates

Load at P2 (lane table), P3 (agent briefs), P5 (review messages) and P6 (G5 ask). Fill every field. Replace angle-bracket placeholders. Do not leave a placeholder in a brief that is sent.

## 1. Lane table
Save as `00_engagement/multi-agent-team__lane-table.md`.
```
# Lane table: <engagement-slug>   (workstream preset: <preset>)   (date)

| Lane | Agent | Mode | Model | Reads | Writes (only) | Risk | Check | Done when |
|---|---|---|---|---|---|---|---|---|
| L1 intel | market-intel-analyst | parallel | sonnet | brief, profile | 20_research/market-intelligence__* | stale sources | Manager opens file; G1 numbers | G1 |
| L2 icp | customer-insights-analyst | parallel | sonnet | brief, inputs | 40_strategy/customer-research__* | thin evidence | evidence tier labels | ICP criteria saved |
| L3 prospects | prospector | sequential after L1 | sonnet | account universe, ICP | 20_research/*prospects-raw.json | degraded extraction | first 3 rows vs screen | G2 |
| L3b browser extract | Manager | sequential | n/a | search plan | extraction file | platform limit | log of strings | rows returned |
| L4 qualify | qualification-analyst | sequential after L3 | sonnet | raw rows, scorecard | 30_analysis/*scored.json | score inflation | arithmetic check | G3 |
| L5 messages | copywriter | sequential after L4 | sonnet | Tier A/B, profile voice | 50_assets/*messages.json | invented detail | char count, evidence pointers | all drafted |
| L6 QA | qa-red-team (fresh) | gated after L5 | opus | artifact, evidence, profile, rubrics | 30_analysis/qa-red-team__eval-* | author bias | no drafting context given | G4 |
| L7 approval | Manager | gated | opus-class | approval package | approvals.md | scope creep | exact text hash | G5 |
| L8 execute | Manager | gated, serial | n/a | approved list | 60_execution/*log.jsonl | limit, duplicate | verify each | G6 |
| L9 measure | revops-analyst | after L8 | sonnet | logs, platform extract | 70_measurement/revops-analyst__* | mismatch | recompute | G7 |

Model routing: Opus plans, decides, judges, red-teams. Sonnet writes and analyses. Haiku for bulk extraction or formatting sub-tasks (pass explicitly at spawn).
Parallel set: <lanes>. Serial and Manager-only: sends, posts, spends, shared-record writes.
Shared write surfaces: none (each lane writes only its own paths).
```

## 2. The 8-part agent brief
Save as `00_engagement/briefs/<role>__<n>.md` and pass it as the agent prompt.
```
1. ROLE
You are the <role> for engagement <slug>. Your agent definition is agents/<role>.md; follow it.

2. OBJECTIVE
<one sentence: the outcome this lane must produce, with the number or criterion>

3. CONTEXT
Read workspace/<slug>/00_engagement/brief.md and profiles/<client>.md first.
Decisions that bind you: <paths or lines from decisions.md>. Assumptions in force: <list>.
Prior work to reuse, do not redo: <paths>.

4. INPUTS
<data-room paths, one per line>
Do not read: <paths excluded to avoid bias; for qa-red-team this includes drafting notes>

5. CONSTRAINTS (hard rules)
- Never contact anyone, publish, spend or use a paid or Premium feature. Return drafts and data.
- You cannot drive the signed-in browser; if needed, return a browser handoff spec.
- No invented facts. Label claims Proven, Inferred or Unknown; cite a source for Proven.
- Client rules from the profile: <exclusions, banned claims, limits>
- Scoring or QA config: read 00_engagement/multi-agent-team__scorecard-config.json
- Time box: <minutes or max searches>; stop and report if you hit a platform limit.

6. OUTPUT CONTRACT
Write only: <path> (<schema or format>)
Required fields or sections: <list>
Header: engagement slug, role, date, inputs used, status.

7. QUALITY BAR
<3 to 5 checkable criteria from the agent file plus engagement-specific ones>

8. DONE DEFINITION AND STAND-UP
Done = output file exists, parses, meets the contract, and you re-read it.
End with:
Done: ...
Findings: ...
Gaps: ...
Risks: ...
Confidence: High | Medium | Low, <why>
Next: ...
STATUS: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
```

### Role-specific fill-ins
| Role | Objective line (example) | Extra constraint |
|---|---|---|
| market-intel-analyst | "Rank segments and list at least <n> target accounts, each with a source, trigger and exclusion flag." | web research only; primary sources first |
| customer-insights-analyst | "Produce an evidence-tiered ICP, anti-ICP and persona cards for <segments>." | no invented quotes |
| gtm-strategist | "Recommend <the decision> with options scored on effort, cost, impact, confidence, risk." | answer first; kill criteria |
| prospector | "Return at least <n> raw rows (2.5 times <target>) with evidence, account-based search first." | simple 2 to 4 word strings; browser steps as a handoff spec |
| qualification-analyst | "Score and tier <file> with the config; list borderline rows." | disqualifiers first; reasons per component |
| copywriter | "Draft one message per Tier A and B row within <limit> characters, 2 variants per segment." | profile voice samples; no claims outside the profile |
| content-strategist | "Diagnose past performance, then plan and draft <n> posts for <window>." | analytics required; true stories only |
| revops-analyst | "Reconcile approved, logged and platform-verified items; compute metrics; write the retro." | never edit logs |
| qa-red-team | "Evaluate <artifact> against <rubrics>; verify claims by fetching sources; return verdict and fix list." | fresh; no drafting context; never edits |
| sales-strategist | "Prepare <discovery plan or qualification or proposal> for <opportunity slug>." | conversation facts only; no committed prices |

## 3. Review loop messages
**Manager to QA (new instance each cycle)**
```
Evaluate workspace/<slug>/<artifact path>. Evidence it cites: <paths>. Profile: <path>. Rubrics: <names>.
Round: <1|2>. Write to <path>. You have not seen the drafting; judge the artifact alone.
Return the 6-line stand-up and the status line.
```
**Manager to the drafting agent (same instance, SendMessage)**
```
QA round <n> verdict: REVISE. Fix list (unchanged from <eval path>):
1. <item id>: <defect> | rule: <rule> | evidence: <pointer>
2. ...
Revise only these items. Keep passing items as they are. Re-count characters. Re-verify each personal detail against evidence.
Write <path>-v<n+1> and append one line per fix to <revision-log path>. Return the stand-up.
```
**Round 2 failure ruling (decisions.md entry)**
```
<date> | item <id> | QA rounds 2 | remaining defects: <...> | ruling: drop / fresh writer from round 1 / escalate in the ask | reason: <...>
```

## 4. Conflict log entry (decisions.md)
```
<date> | CONFLICT | <role A> says <position + evidence path> | <role B> says <position + evidence path>
Strategist recommendation: <...> | Ruling by Manager: <...> | Reversal evidence: <what would change this>
```

## 5. Stand-up (internal, after every gate; save to status.md)
```
## <date> <gate> stand-up
Passed: <criteria met with numbers>
Failed or short: <criteria missed, shortfall, ruling>
Blockers: <none | list with owner>
Agents run: <role, model, status> (only agents that actually ran)
Next: <next lane and owner>
```

## 6. G5 approval package
Save as `50_assets/multi-agent-team__approval-package-AP-<nnn>.md`. Send the client one consolidated message built from it.
```
# Approval request: <engagement-slug>   (date)

Recommendation: <what to do, expected result, cost: none | specify>
Scope if you say yes: <n items, channel, pace, daily cap, start and end>

## Items (exact text)
| Item ID | Person or item | Organisation | Role | Tier | Segment | Variant | Rendered text | Chars | SHA-256 | Evidence | Order |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Decisions needed (recommended answer in bold; reply "yes" to accept all)
1. Borderline: <person>, <why>. Recommended: **<include | exclude>**.
2. Rule conflict: <rule vs promising item>. Recommended: **<ruling>**.
3. Reserves: <n> held back. Recommended: **keep in reserve**.
4. <Any other decision that changes outcome, audience or cost>

## Separate confirmation (only if applicable)
Premium or paid feature: <feature, label text seen at G0, possible cost>. Use it? Recommended: **No**. (Answer on its own; a yes here is not implied by approving the list.)

## Guardrails during execution
One item at a time, verified and logged. I stop on any limit, error, checkpoint, CAPTCHA or Premium prompt and report. Approval covers only the items and exact text above, in this engagement. Any change to text or list needs a new yes.
```

## 7. Retro template
Save as `90_retro/multi-agent-team__retro.md`.
```
# Retro: <engagement-slug>   (date)
Results (outcomes, by exact status): attempted <n> | sent <n> | verified <n> | replied <n> | meetings <n> | opportunities <n>
By segment, tier, variant (with counts; small samples marked): <table>
What converted and why (evidence): ...
What failed (searches, angles, agents, gates): ...
QA failures that repeated: ...
Proposed changes (max 5; each with evidence, scope, artifact to change): ...
Corrections logged this cycle (scope; promote on second occurrence): ...
Open items and next cycle plan: ...
```
