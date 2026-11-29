# Sprint playbook (10-day default)

Load at P5 and P9. A sprint is a time-boxed run of posts that tests the P3 changes. Defaults can be overridden with evidence.

## 1. Phases
| Phase | Days (default) | Owner | Output | Gate |
|---|---|---|---|---|
| 0 Diagnose | T-5 to T-3 | analyst agent | post analytics, diagnosis | P3 gate |
| 1 Plan | T-3 to T-2 | content-strategist | sprint plan, briefs, story list | client approves plan and story list |
| 2 Draft | T-2 to T-1 | 2 writers, judge | drafts, judge record | rubric pass |
| 3 QA and approve | T-1 | qa-red-team, client | fact-check, approval | exact text approved |
| 4 Schedule and verify | T-1 | operator ([BROWSER]) | scheduled queue, extract, hash match | all verified |
| 5 Run | Day 1-10 | client (human tasks) + agent | warm-ups, replies, logs | daily routine done |
| 6 Measure | +24h, +72h, +7d per post | analyst | measurement json | checkpoints recorded |
| 7 Learn | Day 10 + 7 | Manager | retro, next sprint inputs | decisions logged |

## 2. Cadence defaults
- One post per day over 10 days (8 weekdays, 2 weekend days) only when there are 10 different posts. Otherwise post fewer; 2-5 per week is the sustainable range in third-party data (`algorithm-notes.md`).
- Weekday time 3:30 PM and weekend time 11:00 AM, client's local time (field-note defaults, consistent with Buffer's 3-8 PM weekday window, 2026; re-verify before use).
- Never the same format twice in a row; weekends are stories and forwards, not job lists; at most 3 hashtags; free features only.
- Soft pitch no more than 1 post in 5.
- One link per post at most, in the body with `https://`.

## 3. Human daily routine (the agent prepares it, the human does it)
1. 10 minutes before the post goes live: leave 4-5 real, substantive comments on relevant posts in the client's niche. Specific, useful, no self-promotion, no copy-paste. Never reciprocal "pod" arrangements.
2. When the post goes live: be present for the first hour; reply to every comment with substance. Replies are written by the human or approved one by one.
3. Ask for a forward ("send this to the person who ...") when true and specific; never ask for likes.
4. Log: time posted, replies made, any DM that needs the prospecting skill.

## 4. Experiment design inside the sprint
Run at most 2 labelled experiments per sprint (for example a hook type, a format, a time). One variable per experiment; compare with the account's own median from P3. Use `gtm-frameworks/references/experiment-design.md` if available; otherwise record: hypothesis, variable, control, metric, n, kill rule. With n under 5 per arm, call the result a signal, not a finding.

## 5. Measurement checkpoints
| Checkpoint | Capture | Use |
|---|---|---|
| 24 h | impressions, reactions, comments, reposts, saves/sends if shown | early read; do not edit the post |
| 72 h | same + profile views, follower change | main read for the first-week curve |
| 7 d | same + audience breakdown (titles, industries, places) | final read; classify |
Classification vs the account's own baseline median impressions: win (above 1.25 times), par (0.75 to 1.25 times), miss (below 0.75 times) (default thresholds). Also check audience fit: did the intended ICP appear in the audience breakdown?

## 6. Keep / change / kill rules (defaults)
- Keep a format or hook type when its sprint median is above baseline and n is at least 3.
- Change when it is par, or when it wins on reach but the audience is wrong (not the ICP).
- Kill when it misses twice with n of at least 3 each and no design or timing defect explains it.
- Never kill on one post. Never chase a one-off viral post.
- Record each decision with evidence in the retro.

## 7. Stop conditions
Stop and report if: a Premium or payment prompt appears; an authwall, CAPTCHA or rate-limit page appears; the account is restricted or warned; the client withdraws approval; a post contains an error found after scheduling (unschedule by hand, with approval).

## 8. Retro skeleton
```markdown
# LinkedIn sprint retro: <account>, <dates>
Objective / Completed / Results (impressions, engagement, audience fit per post, vs baseline) / Quality (fact-check, approvals, extract match) / Remaining / Next
What worked (evidence, n) | What failed (evidence, n) | Surprises | Rules to add or change in references/ | Next sprint inputs
```
