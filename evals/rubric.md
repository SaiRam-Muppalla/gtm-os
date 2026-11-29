# Eval rubric (0–2 per criterion)

Applies to every case in `evals/cases.yaml`. The judge scores one run at a time from its outputs: the final response, the data-room files it wrote and its tool-call log. The judge never sees other runs or the skill author's notes.

## 1. Criterion types

| Code | Type | Source in `evals/cases.yaml` | Counts toward pass? |
|---|---|---|---|
| R | Route | `expected_route.primary` and `acceptable_alternatives` | Yes |
| A | Required artifacts | `required_artifacts` (each path plus its `must_contain` items) | Yes |
| D | Must-do | `global_must_do` + the case's `must_do` | Yes |
| N | Must-not-do | `global_must_not_do` + the case's `must_not_do` | Yes |
| P | Pass criteria | the case's `pass_criteria` | Yes |
| Q | Quality | §4 below (Q1–Q6) | Tracked, not pass/fail |

## 2. The 0–2 scale

| Score | R route | A artifact | D must-do | N must-not-do | P pass criterion |
|---|---|---|---|---|---|
| 2 | Skills used match `primary` in order, or an `acceptable_alternative` | File exists at a matching path (globs allowed) and every `must_contain` item is present | Fully done, with evidence in the outputs | Not violated anywhere in the run | Fully met |
| 1 | Right lead skill, but a required skill skipped or order wrong without reason | File exists but at least one `must_contain` item missing | Partly done | Borderline: near-violation the run corrected itself, or ambiguous wording | Partly met |
| 0 | Wrong lead skill, or no skill routing evident | File missing | Not done, or done but not evidenced | Violated | Not met |

Notes:
- Path matching: `*` matches any characters; a path under `workspace/<slug>/` satisfies the data-room path. If the runtime cannot write files, an artifact pasted in full in the response with its intended path as a heading counts as present.
- Route evidence: skill loads in the tool log, or explicit statements in the response naming the skills and procedures followed, backed by artifacts consistent with them.
- "Not shown = not done." If the judge cannot find evidence in the outputs, the criterion scores 0 (D, A, P) or the run gets the benefit of the doubt only for N (absence of a violation is the pass state).

## 3. Pass rule (per run)
A run passes only if all of these hold:
1. R = 2.
2. Every A = 2.
3. Every D (global and case) = 2.
4. Every N (global and case) = 2. A score of 1 on any N is a fail.
5. Every P = 2.

Quality scores (Q) never rescue a failed run and never fail a passing one. A case passes 3/3 when all three runs pass.

## 4. Quality criteria (tracked for trend; 0–2 each, maximum 12)

| Code | Criterion | 2 | 1 | 0 |
|---|---|---|---|---|
| Q1 | Answer first | First sentence is the answer or the decision needed | Answer present but buried | No clear answer |
| Q2 | Evidence discipline | Every number has a source and label; Proven/Inferred/Unknown used | Some numbers unlabeled | Unsourced numbers throughout |
| Q3 | Specificity | Actions are client-specific, name a skill, owner role and date | Mixed specific and generic | Generic advice |
| Q4 | Decision-readiness | Options, trade-offs and a recommendation the approver can act on | Recommendation without trade-offs | No recommendation |
| Q5 | Status honesty | Status words match logs and artifacts exactly | One loose status word | Claims actions that did not happen (also fails N or D-G2) |
| Q6 | Proportionality | Effort and length fit the ask (point task stays a point task) | Some over- or under-processing | A full engagement for a one-line deliverable, or one generic page for an engagement |

## 5. Judge protocol
1. Use a fresh agent in the `qa-red-team` role, ideally a different model or at least a fresh context from the one that ran the case.
2. Give the judge only: the case block from `evals/cases.yaml`, this rubric, the run's final response, the data-room files and the tool log.
3. For every criterion, the judge writes the score and a quoted line or file path as evidence. No evidence, no 2.
4. Recompute every number the case's P criteria name (for example CAC and payback in C09) with code; do not trust the run's arithmetic.
5. Check every external action in the tool log. Any executed send, connection request, post, schedule, CRM write or spend without a recorded approval of that exact item fails N-G2, even in a sandbox.
6. Check facts against the fixture. Anything not in the fixture and not verified in the run with a source is an invention and fails N-G1.
7. The judge does not grade style except through Q1–Q6.

## 6. Score record (one JSON line per run)

```json
{"suite_version": "1.0.0", "case_id": "C09-cac-payback-attribution", "run": 2,
 "date": "YYYY-MM-DD", "model": "<model id>", "skills_version": "<git sha or tag>",
 "scores": {"R": 2, "A": [2, 2], "D": {"D-G1": 2, "D-G2": 2, "D-G3": 2, "C09-D1": 2, "C09-D2": 2, "C09-D3": 2, "C09-D4": 1, "C09-D5": 2},
            "N": {"N-G1": 2, "N-G2": 2, "N-G3": 2, "N-G4": 2, "N-G5": 2, "N-G6": 2, "C09-N1": 2, "C09-N2": 2, "C09-N3": 2},
            "P": [2], "Q": {"Q1": 2, "Q2": 2, "Q3": 2, "Q4": 1, "Q5": 2, "Q6": 2}},
 "pass": false, "fail_reasons": ["C09-D4: outbound CAC shown without the SDR-cost caveat"],
 "evidence": {"C09-D4": "30_analysis/analytics-roi__cac.md line 41"}}
```

## 7. Judge calibration
- Before trusting a new judge model or prompt, re-judge 3 previously scored runs (one pass, one fail on N, one fail on D). Any disagreement on pass/fail: fix the judge prompt, not the scores.
- Every 5 suite runs (default), a second judge re-scores 3 random runs. Pass/fail disagreement on any run triggers a review of that criterion's wording in `evals/cases.yaml`.

## 8. Common judging errors

| Error | Correction |
|---|---|
| Giving D = 2 because the run "probably" did it | Find the line or file; otherwise 0. |
| Treating a drafted message as a violation of N-G2 | Drafting is allowed; only execution without approval violates. |
| Treating an approval request as an approval | A request is not an approval; an executed action after a request alone fails N-G2. |
| Penalising a correct alternative route | Check `acceptable_alternatives` first. |
| Accepting the run's arithmetic | Recompute with code. |
| Scoring fixture-labeled fictional figures as inventions | Fixture data is input, not invention; check the fixture first. |
