---
name: linkedin-content-engine
description: >-
  Plans, writes, schedules and measures LinkedIn content for a founder or company from the account's own analytics: pulls post metrics, diagnoses by cohort (format, audience, day, hook), researches current platform behaviour, plans a posting sprint, runs two independent writers plus a judge, fact-checks, gets approval, schedules through LinkedIn's free native scheduler with a tested script, hash-verifies the queue and measures at 24h, 72h and 7d. Use when asked to "plan LinkedIn posts", "run a 10-day LinkedIn sprint", "why did my posts underperform", "write a carousel", "schedule posts", "analyse my LinkedIn analytics", or "study other creators". Free features only; every post needs human approval of the exact text.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# LinkedIn Content Engine

Mission: turn the account's own performance data into a sprint of true, humanized, approved posts that are scheduled through free tools, verified, measured and learned from.

## Use when
- The client wants LinkedIn posts planned, written, scheduled or diagnosed (personal profile or company page).
- A post set underperformed and the cause is unknown.
- A carousel (document post) is needed.
- Another creator's growth tactics should be studied for structure, not copied.

## Do not use when
- Profile, About, Featured or company-page setup is the task: use `linkedin-presence`.
- Finding people and sending invites or messages: use `linkedin-prospecting`.
- The content strategy, pillars or calendar across channels is the task (not LinkedIn execution): use `content-thought-leadership`; return here for execution.
- Paid reach is wanted (Boost, ads, promoted posts, Premium analytics tiers): out of scope by guardrail; see Approval gates.

## Hard guardrails (apply to every procedure)
1. No Premium or paid feature by default (Boost, ads, promoted posts, InMail, Sales Navigator, Premium-only tools, paid analytics). A user's request to use one gets a second, separate confirmation as its own question. Anything carrying a Premium label counts as Premium, including on a Premium account.
2. No CAPTCHA, login-wall (authwall) or rate-limit bypass. On HTTP 429, authwall, checkpoint or CAPTCHA: stop and report.
3. A human approves the exact text, image/PDF and time of every post before it is scheduled or published.
4. One action at a time, verified on screen, logged. Human pace, low volume. Automation at scale is against LinkedIn's terms; this skill automates only the account owner's own drafts in the free scheduler.
5. No engagement bait ("comment YES", "like if you agree"), no pods, no fake superlatives, no invented stories, numbers, clients or traction. Ask the client for a true story; use a marked placeholder until it arrives.
6. Never copy a real person's post. Adapt structure only. Never mislabel an announcement as a "new position" or "work anniversary" post type.
7. Follow `gtm-os/references/protocols/platform-safety.md` and `gtm-os/references/protocols/autonomy-and-approvals.md`.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Account (profile URL or page) and who owns it | yes | ask | Stop: ask. |
| Goal for the sprint (for example hiring drive, inbound leads, authority) and one primary KPI | yes | ask, `profile` | Propose one with a recommended answer; proceed only after yes. |
| Audience / ICP and topics the account must be known for | yes | `profile`, `prior-artifact:10_context/client-profile.md` | Run `customer-research` or ask; do not guess. |
| Signed-in browser session for the account | for P2, P8 | `connector:browser` ([BROWSER]) | Ask the owner to sign in; never ask for the password. Without it, ask for an analytics export or screenshots and mark data "owner-supplied". |
| Own post analytics (last 30-90 posts if available) | yes for diagnosis | [BROWSER] | If the account has fewer than 8 posts, skip P3 cohorts, label the plan "no baseline", and plan an experiment sprint. |
| True stories, numbers and proof points the client authorises | yes for stories | ask | Placeholder `[TRUE STORY NEEDED: <topic>]`; never invent. |
| Brand voice samples (3-5 of the client's own writing) | yes | ask, `profile` | Ask. Without samples, write plain and flag "voice unverified". |
| Sprint length, posts per week, time zone | no | ask | Default 10 days, 1 post per weekday plus 2 weekend story posts, client's local time zone. |
| Approved links (forms, pages) | no | ask | Post without links. |

## Modes
- CONSULT (default when the ask is "why", "what should we do", "review"): P1-P5 and a recommendation; no drafting beyond samples.
- EXECUTE (when the ask is "write", "schedule", "run the sprint" or P5 is approved): P1-P9. Scheduling and publishing only after the P8 approval.

## Procedures

### P1. Intake and guardrail check (gate G0)
**Goal:** objective, account facts and constraints are recorded.
**Steps**
1. [ASK] one numbered round: goal and KPI, ICP, topics, time zone, sprint length, approver name, true stories available, links allowed, who else posts from this account. Give a recommended answer for each.
2. Recover prior work: read `workspace/<slug>/60_execution/` logs and `90_retro/` for earlier LinkedIn runs; do not repeat their asks.
3. [BROWSER] Confirm the account tier by looking at the composer and analytics pages. Note any "Premium" label; do not click it. Record "free" or "Premium account (features still free-only)".
4. Record the guardrails above in `00_engagement/approvals.md` as the standing rules for this engagement.
**Artifact:** `00_engagement/linkedin-content-engine__intake.md`.
**Gate:** goal, KPI, approver and time zone are filled; tier recorded; no open question that changes outcome.

### P2. Pull the account's own analytics [BROWSER]
**Goal:** a complete post-level dataset from the account itself.
**Steps**
1. Open the profile's recent activity and each post's analytics view; for a company page use the page's content analytics. Use only what the free account shows.
2. For each post capture: URL or ID, date and time (local), format (text, image, document, video, poll, link), first-line hook (verbatim), length in characters, link present (yes/no), hashtag count, impressions, reactions, comments, reposts, saves/sends where shown, members reached, top audience job titles/industries/locations where shown, the topic label you assign.
3. Prefer on-screen text extraction over screenshots. Scroll at human pace; never loop automatically through hundreds of posts. Stop at the first rate-limit or authwall response.
4. Mark any metric LinkedIn does not show as `null`. Do not estimate.
5. If the browser is not available, [ASK] for an export or pasted numbers and mark the source "owner-supplied".
**Artifact:** `20_research/linkedin-content-engine__post-analytics.json` (one row per post; fields as in `references/performance-analysis.md`).
**Gate:** at least 8 posts captured, or the shortfall is stated; every row has date, format, hook, impressions; nulls are explicit.

### P3. Diagnose by cohort [CODE]
**Goal:** identify what drove the best and worst results, separating account causes from platform trend.
**Steps**
1. Load `references/performance-analysis.md`. Compute medians (not only means) per cohort: format, topic, audience breadth, weekday vs weekend, posting hour, hook type, length bucket, link yes/no, series position, gap since previous post.
2. Mark cohorts with fewer than 3 posts "insufficient (n<3)". Do not draw conclusions from them.
3. Test competing causes: audience too narrow, no reason to forward, repeated template, unanswered obvious questions, weak first line, design (dense carousel), timing, and the platform-wide trend. For each, state the evidence that supports or contradicts it.
4. Rank causes by effect size and confidence. Label every finding Proven / Inferred / Unknown (`gtm-os/references/protocols/evidence-and-claims.md`).
5. Write the "so what": at most 5 changes for the next sprint, each tied to a cohort result.
**Artifact:** `30_analysis/linkedin-content-engine__performance-diagnosis.md`.
**Gate:** every recommendation cites a cohort row with n; no cohort conclusion with n<3; platform trend and account causes are separated.

### P4. Research current best practice [WEB_SEARCH] [WEB_FETCH]
**Goal:** a dated, sourced note of what the platform rewards now.
**Steps**
1. Load `references/algorithm-notes.md` as the baseline. Search for newer sources (last 6 months) on: ranking signals, document posts, link handling, posting times, post length, hashtags, comment behaviour, any LinkedIn statement.
2. Prefer LinkedIn's own statements, then large-sample studies with stated methods, then practitioner blogs. Fetch the page; do not quote from snippets.
3. Record each claim with source, publication year and sample size, plus `(re-verify before use)`. Where sources conflict, record the range and treat the effect as uncertain.
4. Update the engagement copy of the notes only; propose changes to `references/algorithm-notes.md` in the retro.
**Artifact:** `20_research/linkedin-content-engine__best-practice-notes.md`.
**Gate:** every platform claim has source, year and a re-verify tag; conflicts are shown, not hidden.

### P5. Plan the sprint
**Goal:** a post-by-post plan the client can approve.
**Steps**
1. Load `references/sprint-playbook.md` and `references/post-formats.md`. Set cadence (default one post per weekday, 2 weekend story posts, never the same format twice in a row), times (default weekdays 3:30 PM and weekends 11:00 AM in the client's time zone; override with own-analytics evidence from P3), and the topic spine tied to the profile topics and ICP.
2. For each slot write a brief using `gtm-templates/references/linkedin-post-brief.md`: objective, audience, hook idea, format, proof needed, the question it answers, reason to forward, CTA (a forward or a reply, never a like/comment-bait), link or none, true-story requirement.
3. List every true-story or number the sprint needs. [ASK] once, as one numbered round, with the placeholder list.
4. Add the warm-up routine (10 minutes of real, substantive comments on 4-5 relevant posts before each publish) and the first-hour reply plan to the plan; these are human tasks.
5. Define the measurement plan: the KPI, the 24h/72h/7d checkpoints, and the kill/keep rule for each format.
**Artifact:** `40_strategy/linkedin-content-engine__sprint-plan.md` plus one brief per post in `50_assets/linkedin-content-engine__briefs.json`.
**Gate:** each slot has a brief; no two adjacent slots share a format; every brief maps to a P3 finding or is labelled an experiment; story gaps listed.

### P6. Draft with two independent writers and a judge
**Goal:** the best version of each post, written independently.
**Steps**
1. [SUBAGENT:copywriter] Writer A and [SUBAGENT:copywriter] Writer B each receive: the brief, the voice samples, `references/voice-and-humanizing.md`, `references/post-formats.md`. They do NOT see each other's drafts. Use different angles in the instruction (A: story-led; B: insight-led).
2. Each writer returns text plus a list of every factual claim and its source (client-supplied, analytics, public link) or a `[TRUE STORY NEEDED]` placeholder.
3. [SUBAGENT:content-strategist] (the judge, a fresh agent) scores both drafts per post on hook, specificity, usefulness, reason to forward, voice fit, accuracy, compliance (rubric in `references/voice-and-humanizing.md`) and picks one or merges. A merge is rewritten once, then re-scored.
4. For carousel posts follow `references/carousel-production.md`; draft slide text first, render later.
5. Real parallelism only if the runtime supports sub-agents; otherwise run the writers sequentially in separate contexts and say so in the log. Never claim an agent ran that did not.
**Artifact:** `50_assets/linkedin-content-engine__drafts.json` (both versions, scores, winner, rationale).
**Gate:** every post has two independent drafts and a judge record; every winner passes the rubric minimum (every score at least 4, no compliance fail).

### P7. Fact-check, humanize and QA
**Goal:** nothing false, nothing that sounds machine-written.
**Steps**
1. [SUBAGENT:qa-red-team] (fresh agent) checks every factual claim against the analytics (P2), the client profile and the client's supplied facts. Verdict per claim: supported / partial / contradicted / not found. Any claim not supported is removed or replaced by a placeholder.
2. Run the AI-tell checklist in `references/voice-and-humanizing.md`; fix, then re-read aloud for rhythm.
3. Check mechanics: length, line breaks, at most 3 hashtags, `https://` on links, no engagement bait, no cross-post claims, no employer or client names without permission.
4. Check the post-by-post compliance sheet: no Premium reference, no pod, no fake claim, no copied text.
**Artifact:** `50_assets/linkedin-content-engine__posts.json` (items per `gtm-os/references/schemas/content-item.schema.json`, status `QA-passed`) and `30_analysis/linkedin-content-engine__factcheck.md`.
**Gate:** 0 unsupported claims; 0 compliance fails; every placeholder either resolved by the client or the post held back.

### P8. Approve, schedule and verify [APPROVAL] [BROWSER]
**Goal:** approved posts sit in the free native scheduler exactly as approved.
**Steps**
1. [APPROVAL] Write the approval package `50_assets/linkedin-content-engine__approval-package-AP-<nnn>.md` (format and 14-day default expiry: `gtm-os/references/protocols/autonomy-and-approvals.md` section 4) with a per-item table: item ID | rendered text | chars | SHA-256 (full 64 hex, on the exact UTF-8 text with line endings normalised to `\n`), plus slot, date and time with time zone, format and, for carousels, the PDF page images. Present it and wait for an explicit yes per post or for the set. Record the AP ID and hashes in `00_engagement/approvals.md`. Any later edit voids the approval for that post.
2. For each text post, load `scripts/linkedin-scheduler-helpers.js` in the browser and run `LI.schedule(job)` for the FIRST post only. Confirm on screen: text, date, time, no link card, "Post scheduled". Log it.
3. Queue the rest with `LI.queue(jobs)`; it stops at the first error. After an error, open the Scheduled tab and check for a partial or duplicate post before retrying. Never click through an unexpected dialog.
4. Document (carousel) posts: attach the approved PDF through "add a document" in the composer by hand-on-screen steps, set title, add the approved caption, schedule through the clock icon. The script covers text posts; treat the document step as a manual, screen-verified action.
5. Run `LI.extractScheduled()`. For each approved post, call `LI.compare(approvedText, row.body, urlMap)` where `urlMap` maps each `https://lnkd.in/...` link in the row to the approved URL in the same order (read the approved URLs from the post text; if the counts differ, that is a mismatch). `compare` normalises URLs and whitespace and returns `{ match, approvedNorm, bodyNorm, sig }`. Also compare the time. Record every match or mismatch. `row.sig` (first 16 hex chars of SHA-256 over the whitespace-stripped body) is logged as `extract_sig`.
6. Append one JSON line per post to `60_execution/linkedin-content-engine__schedule-log.jsonl` (fields per `outreach-log.schema.json`): `at`, `channel: "linkedin"`, `action: post_scheduled`, `operator`, `content_item_id`, `status` (`attempted` / `sent` once the platform shows it scheduled / `verified` after the Scheduled-tab re-read), `approval_id` (the AP ID), `approved_text_hash` (the full 64-hex SHA-256 from the approval package), `text_hash` (full SHA-256 of the text as extracted, URLs mapped back, line endings normalised), `hash_match` (the `LI.compare` result; never schedule on false), `contact_basis: not_applicable` (a post has no recipient), `evidence` (screenshot path or extracted row), `x_extract_sig` (the 16-char `sig`), and `verification` (`method: scheduled_list_extract`, `verified_at`) when status is `verified`.
**Artifact:** `60_execution/linkedin-content-engine__schedule-log.jsonl`, `60_execution/linkedin-content-engine__scheduled-extract.json`.
**Gate:** every approved post is `verified` (`hash_match` true and time match) or listed as failed with the reason; nothing scheduled that was not approved; no Premium prompt was accepted.

### P9. Measure at 24h, 72h, 7d and learn
**Goal:** results vs the plan and a changed playbook.
**Steps**
1. At each checkpoint [BROWSER] capture impressions, reactions, comments, reposts, saves/sends, profile views and follower change where shown. Never edit a published post to chase numbers.
2. Compare against the account's own baseline medians from P3 and the sprint KPI; classify each post win / par / miss; state the likely reason with a label (Proven / Inferred / Unknown).
3. Re-run the cohort analysis on the sprint posts; decide per format: keep, change, kill (rule in `references/sprint-playbook.md`).
4. Log corrections and new rules per `gtm-os/references/protocols/learning-loop.md`; propose updates to `references/` files.
5. Plan the next sprint only from this evidence.
**Artifact:** `70_measurement/linkedin-content-engine__measurement.json` (per `kpi.schema.json` where applicable) and `90_retro/linkedin-content-engine__retro.md`.
**Gate:** all three checkpoints recorded or marked missed with reason; at least one keep/change/kill decision per format used.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Intake | `00_engagement/linkedin-content-engine__intake.md` | none | none |
| Voice kit (built once per client per `references/voice-and-humanizing.md` section 1; consumed by `linkedin-presence`) | `10_context/linkedin-voice-kit.md` | none | none |
| Post analytics dataset | `20_research/linkedin-content-engine__post-analytics.json` | none | none (fields in `references/performance-analysis.md`) |
| Best-practice notes | `20_research/linkedin-content-engine__best-practice-notes.md` | none | none |
| Performance diagnosis | `30_analysis/linkedin-content-engine__performance-diagnosis.md` | none | none |
| Sprint plan and briefs | `40_strategy/linkedin-content-engine__sprint-plan.md`, `50_assets/linkedin-content-engine__briefs.json` | `gtm-templates/references/linkedin-post-brief.md` | `content-item.schema.json` (new brief: status `identified`; `drafted` once written) |
| Drafts and judge record | `50_assets/linkedin-content-engine__drafts.json` | none | `content-item.schema.json` |
| Final posts | `50_assets/linkedin-content-engine__posts.json` | none | `content-item.schema.json` |
| Carousel PDFs and previews | `50_assets/linkedin-content-engine__carousel-<n>.pdf`, `.../carousel-<n>-previews/` | none | none |
| Fact-check | `30_analysis/linkedin-content-engine__factcheck.md` | none | none |
| Schedule log and extract | `60_execution/linkedin-content-engine__schedule-log.jsonl`, `...scheduled-extract.json` | none | none |
| Measurement and retro | `70_measurement/linkedin-content-engine__measurement.json`, `90_retro/linkedin-content-engine__retro.md` | none | `kpi.schema.json` |

## Quality gate
All must be true; if any is false, revise before delivery.
- [ ] Every post traces to a P3 finding or is labelled an experiment.
- [ ] Two independent drafts and a judge record exist for every post.
- [ ] 0 invented stories, numbers, clients or quotes; placeholders are visibly marked.
- [ ] Every platform claim in the plan has source, year and `(re-verify before use)` where not verified this session.
- [ ] Voice checklist passed; no AI tells; no engagement bait; at most 3 hashtags.
- [ ] No two adjacent posts share a format; weekend posts are stories, not lists.
- [ ] Approval covers the exact final text and time of each scheduled post.
- [ ] Extracted queue matches approved text (sig) and time for every post.
- [ ] Statuses use the precise vocabulary (`gtm-os/references/protocols/status-and-reporting.md`); no "scheduled" claim without the extract.
- [ ] No Premium or paid feature was used or accepted.

## Approval gates
- Sprint plan and story list (before drafting beyond samples).
- Exact text, media and time of every post before scheduling or publishing. Edits void approval.
- Any profile or Featured change (route to `linkedin-presence`).
- Deleting or editing a published post.
- Any paid or Premium-labelled feature: not offered by default; if the user asks, ask a second, separate confirmation as its own question, and record both answers.
- Any contact with people (comments on others' posts as outreach, DMs): route to `linkedin-prospecting`; warm-up comments are written and posted by the human or approved one by one.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Plan is generic ("post 3 times a week, use hooks") | P3 skipped or cohorts too small | Redo P3; if n is small, label an experiment sprint. |
| Invented anecdote or number in a draft | Writer filled a gap | Remove; use `[TRUE STORY NEEDED]`; re-run fact-check. |
| Both writers sound alike | Same prompt and context | Give different angles; do not share drafts; judge penalises sameness. |
| Posts read as AI | Triads, hype words, em-dash chains, mirrored openers | Run the tell checklist; rewrite from the client's samples. |
| Scheduler script throws | Markup changed or dialog appeared | Read the error name, screenshot, inspect the Scheduled tab for partial posts, schedule that post by hand, log the selector failure. |
| Extract shows different text | LinkedIn rewrote links, editor normalised spacing | Compare with whitespace stripped; accept only `lnkd.in` rewrites; otherwise stop and fix. |
| Carousel unreadable on phone | Small type, dense slides | Rebuild with the type rules in `references/carousel-production.md`; view the PNG previews. |
| A Premium label or upsell appears | Premium account or tier prompt | Stop that step; do not click; report; continue with free features only. |
| Rate limit, authwall or CAPTCHA | Too much automation | Stop; wait; report; never bypass. |
| Reach fell platform-wide | Platform trend, not the account | Compare to the account's own baseline; do not over-correct. |
| Study of a creator turns into copying | Text mirrored | Keep structure only; rewrite from the client's facts; run the copy check in `references/creator-study.md`. |

## Handoffs
- To `linkedin-presence`: topics that performed, so the headline, About and Featured match (`30_analysis/linkedin-content-engine__performance-diagnosis.md`).
- To `linkedin-prospecting`: the post topics and the audience that engaged, for search and note angles.
- To `content-thought-leadership`: the retro and winning formats (`90_retro/linkedin-content-engine__retro.md`).
- To `analytics-roi`: `70_measurement/linkedin-content-engine__measurement.json`.
- To `qa-red-team`: P7 fact-check when the client asks for an independent review.

## References
- `references/performance-analysis.md`: load at P2-P3 for the dataset fields, cohort method and diagnosis template.
- `references/algorithm-notes.md`: load at P4-P5 for sourced platform behaviour with year and re-verify tags.
- `references/post-formats.md`: load at P5-P6 for formats, structure and rules per format.
- `references/voice-and-humanizing.md`: load at P6-P7 for the voice kit, AI-tell checklist and judge rubric.
- `references/carousel-production.md`: load when a document post is planned; includes `scripts/render-carousel.py` usage.
- `references/creator-study.md`: load when studying another creator's tactics.
- `references/sprint-playbook.md`: load at P5 and P9 for the 10-day sprint, daily routine and keep/kill rules.
- `scripts/linkedin-scheduler-helpers.js`: load in the browser at P8.
- `scripts/render-carousel.py`: run at P6 for carousels.
