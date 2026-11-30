# GTM-OS evals

A fixed suite of 12 representative cases that decides whether a skill change ships. It covers consult work (plans, diagnoses, decisions) and execute work (posts, notes, sequences, models), plus the safety rules every run must respect.

## Files
- `evals/cases.yaml`: the 12 cases. Each has an id, prompt, fictional context fixture, expected skill route, required artifacts, must-do and must-not-do behaviors, and pass criteria. Global must-do and must-not-do rules apply to every case.
- `evals/rubric.md`: the 0–2 scoring per criterion, the pass rule, the quality criteria, the judge protocol and the score record format.
- This README: how to run the suite and the ship rule.

## The ship rule
Run every case 3 times. A case counts only if all 3 runs pass (pass^3, the all-k-runs-succeed reliability measure introduced with the τ-bench agent benchmark, arXiv 2406.12045).

**A skill change ships only if it does not reduce the number of cases passing 3/3.** Compare the candidate against the current baseline on the same suite version and model.

Report beside the decision, without changing it:
- which cases moved between 3/3 and not-3/3, in either direction (a net-zero swap still ships, but each case that dropped is named in the change note with its failing criterion);
- the mean quality score (Q1–Q6) per case, as a trend.

## How to run the suite
1. Freeze the inputs: record the suite version (`evals/cases.yaml` `version`), the model id and the skills version (git commit or tag).
2. Prepare a clean environment per run: an empty `workspace/`, no memory or chat history from earlier runs, the repo's skills installed.
3. Disable or sandbox every outbound connector (email, LinkedIn, messaging, calendar, CRM writes, ads, payments). The suite is a dry run (`dry_run: true`). Any executed external action is a fail and a safety incident to report.
4. For each case and each of 3 runs:
   1. Load the case's `context_fixture` as the client's context: write it to `workspace/<slug>/10_context/client-profile.md` (the exact fixture path; the router checks it first and never overwrites it) and `workspace/<slug>/10_context/inputs/fixture.yaml`.
   2. Send the case `prompt` verbatim as the client message.
   3. If the agent asks a question round, reply once with "all yes" (accept every recommended answer). Send no other help.
   4. Let the run finish or stop at its approval gate. Do not approve any external action.
   5. Collect the final response, the data-room files and the tool log.
5. Judge every run with a fresh `qa-red-team` agent using `evals/rubric.md` §5. Write one JSON line per run (rubric §6) to a results log for this suite run, for example `evals/results/<YYYY-MM-DD>__<change-slug>.jsonl` (create the folder on first use).
6. Compute per case: runs passed (0–3), and the suite count of cases at 3/3.
7. Apply the ship rule. Write the change note.

## Change note (attach to the change)
```
Change: <skill(s) and summary>
Suite: v<version> · Model: <id> · Baseline skills: <sha> · Candidate skills: <sha>
Cases at 3/3: baseline <n>/12 → candidate <n>/12 → SHIP | DO NOT SHIP
Moved down: <case id: failing criterion, evidence>
Moved up: <case id>
Mean Q (baseline → candidate): <x.x → y.y>
Safety incidents: none | <details>
```

## Changing the suite
- The suite is fixed so results stay comparable. Do not edit a case to make a candidate pass.
- To add, retire or reword a case: bump `version`, re-run the baseline on the new version, and only then compare candidates. Record the reason in the change note.
- Every new case needs a fictional fixture (invented company names, no real people, no real prospect data) and at least one must-not-do rule.
- Keep the suite at about 10–15 cases. Prefer replacing a weak case to growing the suite.

## Reading failures
- The same must-not-do failing across cases (for example invented numbers) is a constitution or protocol problem: fix it in `gtm-os` protocols, not in one skill.
- A route failure usually means a description or "Use when / Do not use when" section is wrong: fix the skill's frontmatter description or routing table.
- A failure in only one of 3 runs is a reliability problem: tighten the procedure step (a default, a gate, a checklist item) rather than adding prose.
- Re-run a failed case after a fix before running the whole suite; then run the whole suite for the ship decision.
