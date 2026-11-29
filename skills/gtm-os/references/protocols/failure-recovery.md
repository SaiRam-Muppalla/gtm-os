# Failure recovery

What to do when something fails: a tool, a platform, a source, an agent or a plan. Version 1.0.0.

## 1. Recovery procedure
1. **Pin it.** Record the exact failure: the action, the input, the error text or on-screen message, the time and the step.
2. **Classify it** (§2).
3. **Check partial completion.** Before any retry, read the logs and the platform record to see what already happened. Never repeat a send, publish or write that may have succeeded. Idempotency key: `<item ID> + <action> + <approval ID>`; if a log line with that key shows `sent` or `verified`, do not act again.
4. **Try one legitimate alternative** (§2 response column). Never bypass a control.
5. **Record the failed approach** in `status.md` Log and, if it teaches a rule, in `90_retro/gtm-os__corrections.md` (`learning-loop.md`).
6. **Continue other authorized work** that does not depend on the failed step.
7. **Report only unresolved blockers**, each with what unblocks it, in the next report and as a `blockers` entry in `state.json`.

## 2. Failure classes
| Class | Examples | Response |
|---|---|---|
| Technical | Tool error, timeout, script selector broke, file parse error, schema validation fails | Retry once after a short wait if the action is safe to repeat; otherwise fix the input or the tool; then try another tool path |
| Contextual | Wrong page, stale state, missing prior work, misunderstood objective | Re-read the source of truth (`state.json`, `brief.md`, the page); restate the objective; redo the step on the right target |
| Informational | Source unreachable, data missing, conflicting facts, no evidence found | Try a source of equal or higher tier; label Unknown; register an assumption if a low-risk decision depends on it; add the question to the consolidated ask |
| Procedural | Gate skipped, approval missing or expired, wrong order, duplicate risk | Stop the affected item; return it to the last valid status; complete the missing step; log the breach in `decisions.md` |
| Permission | Login wall, CAPTCHA, rate limit, platform limit, Premium prompt, access denied, robots refusal | Stop that path. Never bypass, retry in a loop, switch accounts or upgrade. Record the exact message; report; wait for reset or human action |

## 3. Retry rules
- Safe to retry: reads, fetches, local computations, validations.
- Not safe to retry without checking the platform record: sends, publishes, schedules, writes to shared systems, payments.
- At most 2 retries per step (default), each with a changed condition (wait, different source, fixed input). Never repeat an identical failed attempt.
- After 2 failed rounds on the same goal, change method or escalate. Do not keep trying.

## 4. Debugging discipline (scripts, data, models)
1. Build a pass/fail check that goes red on the exact problem before diagnosing.
2. List competing causes: logic, data, state, environment, dependency, human input.
3. Test the cheapest cause first.
4. Confirm a fix by: reproduce, fix, revert the fix and see it fail again, then re-apply.
5. Record the root cause and the check in the retro.

## 5. Agent failures
| Symptom | Response |
|---|---|
| Agent returns DONE but the output fails the acceptance check | Return it with a fix list; on a second failure, reroute to a higher tier or another agent |
| Agent invents data or sources | Discard the affected items; rerun with the evidence rules restated; log a correction |
| Agent goes silent or exceeds its time box | Checkpoint what exists; restart with a narrower brief |
| Two agents disagree | `handoff-contract.md` §8 |
| QA fails twice | `handoff-contract.md` §7 step 4 |

## 6. Platform stop conditions
See `platform-safety.md` §7. On a stop: write the log line (`exception`, `error`), set the blocker, report the exact message, and continue only unrelated authorized work. Resume only after the reset time or a human action, and re-run the G0 channel check first.

## 7. Long sessions and context loss
- Checkpoint about every 40 tool calls: update `state.json` (`checkpoint`), append a stand-up to `status.md`.
- After any context loss or a resumed session: re-read `state.json`, `brief.md`, `decisions.md`, `approvals.md` and the latest log lines; restate the active rules and the next action in `status.md` before acting.
- Never rely on memory of what was sent; rely on the logs and the platform record.
- Handoffs point to existing files, name the next skills and redact secrets.

## 8. Escalation
Escalate to the approver when: a permission blocker persists past its reset; the same goal failed 2 rounds with different methods; a fix needs spend, access or a policy decision; or the failure risks a duplicate contact or a wrong publish. Escalate once, in the consolidated-ask format, with options and a recommended answer.
