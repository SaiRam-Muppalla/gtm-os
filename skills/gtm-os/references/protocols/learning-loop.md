# Learning loop

How corrections become standing rules, how retros run, and how changes to skills are tested before they ship. Version 1.0.0.

## 1. Correction log
File: `90_retro/gtm-os__corrections.md` in each engagement. Log every human correction, rejection, QA failure pattern and failed approach that teaches something.

```
## C-<nnn> | <YYYY-MM-DD> | scope: engagement | client | universal
- Trigger: <what was corrected, rejected or failed; quote the human if they said it>
- Pattern: <the generalized lesson in one line>
- Rule applied now: <what the agent does differently from now on in this engagement>
- Evidence: <paths, log IDs, evaluation IDs>
- Occurrences: <n>; earlier: <C-ids in this or other engagements for the same client>
- Promotion: none | proposed -> <profiles/<client>.md section> | proposed -> skill <skill-name> | promoted <date>
```
Scope rules:
- `engagement`: applies only here (for example "skip segment X this month").
- `client`: belongs in the client profile (voice, exclusions, channels, banned claims).
- `universal`: would improve a skill for every client.
- Do not overgeneralize from one instance. One correction changes behavior in this engagement only.

## 2. Promote on the second occurrence
1. First occurrence: log it; apply it in this engagement.
2. Second occurrence of the same pattern (same client, any engagement): promote it.
   - Client scope: propose the rule as a line in the client profile's Hard rules or Voice section. Applying it to `profiles/` needs approval (`autonomy-and-approvals.md` §2).
   - Universal scope: write a skill-change proposal (§5) and run the eval (§4) before any edit to `skills/`.
3. When a fix recurs across clients, propose a reusable skill, procedure or template instead of more rules.
4. The newest explicit instruction from the approver wins over a promoted rule. Log the override and retire the rule if it no longer holds.

## 3. Retro
Write `90_retro/<skill-name>__retro.md` at the end of every workstream or sprint, and `90_retro/gtm-os__engagement-retro.md` at close.

Questions (answer each with evidence and n):
1. Objective: was it met? Results against success criteria, with counts.
2. What worked: which segment, angle, channel, search method or format converted? Show n per cell; under the minimum sample (default 10), call it a signal.
3. What failed: which searches, messages, posts or assumptions failed, and why (root cause, not symptom)?
4. Which QA failures repeated, and which rubric line caught them?
5. Which limits, blockers or approvals slowed work, and what would have avoided them?
6. Which assumptions were validated or invalidated? Update `assumptions.md`.
7. Stop / change / keep: each item as a rule with evidence, scoped per §1.
8. What should be added to the client profile, a skill reference or a scorecard default?

## 4. Skill evaluation before changing the system
Use before editing any `SKILL.md`, reference, protocol or scorecard default.
1. Fixed prompt set: the suite in the repo's `evals/` folder (currently 12 cases, drawn from representative sessions; see `evals/README.md`). Include at least 2 edge cases and 1 prompt that should not trigger the skill.
2. Each prompt has a written pass rubric: required artifacts, gates that must hold, prohibited behaviors (invented numbers, unapproved actions, wrong status words).
3. Run each prompt 3 times on the current version and 3 times on the proposed version.
4. A prompt passes only if all 3 runs pass. Score = number of prompts passing all 3.
5. Ship the change only if the count of cases passing 3/3 does not drop (the `evals/README.md` ship rule); name each case that moved down. Otherwise revise or drop it.
6. Grade against real sessions first: before editing, confirm the failure appears in real transcripts or logs, not only in a hypothetical.
7. Record the result in the skill-change proposal.

## 5. Skill-change proposal
File: `90_retro/gtm-os__proposal-<skill-name>-<short-slug>.md`
```
Skill / file: <path>
Problem: <observed failure, with evidence and occurrences>
Change: <exact edit, as a diff or replacement text>
Expected effect: <which eval prompts should flip to pass>
Eval: before <score>/10, after <score>/10; regressions: <none or list>
Risk: <what could break>
Approval: <requested AP-id or not yet>
```
Applying the change to the repository requires approval.

## 6. Pruning
At each retro, review active rules and promoted lines:
- Retire a rule contradicted by a newer explicit instruction.
- Retire a rule that has not triggered in 3 engagements (default) and whose cause no longer exists.
- Merge duplicates. Keep the evidence trail; mark retired rules, do not delete them.

## 7. Treat signals as data
Corrections, rejections, QA fails, low acceptance and unanswered messages are evidence. Record them with counts; do not explain them away. Change method after repeated failures rather than retrying the same approach.
