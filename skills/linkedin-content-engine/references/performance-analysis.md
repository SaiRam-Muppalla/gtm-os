# Performance analysis: dataset, cohorts, diagnosis

Load at P2 (capture) and P3 (diagnose). Output: `20_research/linkedin-content-engine__post-analytics.json` and `30_analysis/linkedin-content-engine__performance-diagnosis.md`.

## 1. Dataset fields (one JSON object per post)
| Field | Type | Rule |
|---|---|---|
| id | string | Post URL or activity ID. |
| posted_at | ISO datetime, local zone | From the post; note the zone. |
| weekday | Mon..Sun | Derived. |
| hour | 0-23 | Derived, local. |
| format | text / image / document / video / poll / link / article | As LinkedIn shows it. |
| hook | string | The first line, verbatim (what shows before "see more"). |
| hook_type | enum | question / claim / number / story / contrast / open-loop / announcement (assign by rule, see section 3). |
| chars | int | Length of the post text. |
| has_link | bool | Link in the body. |
| hashtags | int | Count. |
| topic | string | One label from the profile's topic list or "other". |
| audience_scope | broad / narrow | Narrow = only a small defined group can act on the post (for example one job type in one city). Assign from the brief or the text; state the rule used. |
| series | string/null | Series name and position. |
| gap_hours | number | Hours since the previous post. |
| impressions, reached, reactions, comments, reposts, saves, sends | int/null | From analytics; `null` if not shown. Never estimate. |
| top_audience | object/null | Top job titles, industries, locations if shown. |
| notes | string | Obvious unanswered questions, design problems, external events. |

Derived: `eng_rate = (reactions + comments + reposts) / impressions` (only where impressions > 0); `comment_ratio = comments / reactions`.

## 2. Capture rules
- Use only free analytics the account shows. Do not open Premium analytics upsells.
- Capture at least 8 posts, ideally 30-90. Record the capture date; metrics grow for days, so exclude posts under 7 days old from baselines or tag them `immature`.
- Keep raw numbers in the dataset; do the maths in [CODE], not by eye.

## 3. Cohort method
Cut the dataset by each dimension below. For each cohort report n, median impressions, mean impressions, median eng_rate. Use the median as the headline; show the mean to expose outliers.
| Dimension | Cuts (default) |
|---|---|
| Format | text, image, document, video, poll, link |
| Topic | per label |
| Audience scope | broad vs narrow |
| Day type | weekday vs weekend; then per weekday |
| Hour | morning (before 12), midday (12-15), afternoon (15-19), evening (19+) |
| Hook type | per type; rule-based: contains "?" in first line = question; starts with a digit = number; first line under 60 chars and no verb-less fragment = claim; contains "..." or "here is why" = open-loop; "I " + past-tense verb = story |
| Length | under 600, 600-1200, over 1200 chars |
| Link | has_link vs not |
| Repetition | same template back-to-back vs varied |
| Gap | under 20 h, 20-48 h, over 48 h since last post |
Rules: cohorts with n < 3 are "insufficient"; never conclude from them. Compare cohorts on the same period. Remove one outlier at a time and see whether the conclusion survives; report if it does not.

## 4. Separate platform trend from account causes
1. Compare the account's early-period median with its later-period median.
2. Check whether the drop appears across all formats (platform or audience-fatigue) or only in some (account cause).
3. A platform-wide decline has been reported (see `references/algorithm-notes.md`); label any platform explanation Inferred unless the account's own cohorts show it.

## 5. Candidate causes to test (from past engagements)
| Candidate cause | Evidence to look for |
|---|---|
| Audience too narrow | Narrow-scope posts have a lower median than broad-scope posts; few people can act on the post. |
| No reason to forward | Low sends/reposts relative to reactions; the post asks for nothing shareable. |
| Repeated template | Impressions fall with each repeat of the same structure. |
| Obvious questions unanswered | Comments ask the same thing (cost, timing, eligibility, location) that the post omitted. |
| Weekend timing | Weekend median below weekday median, with n at least 3 each. |
| Design, not format | A document post underperforms and has dense type; other documents do not. |
| Hook weakness | Posts with a question or number hook beat claim hooks, same topic. |
| Frequency or gap | Posts under 20 h apart split the audience; compare to posts with a longer gap. |
Illustrative reference from a past hiring-drive account (field notes, Oct-Nov 2026): the first 8 posts averaged about 1,848 impressions and later narrow-audience template posts about 623; weekends about 494 against about 773 on weekdays; a dense 11-page carousel in small type underperformed because of the design. These are one account's numbers; do not reuse them as benchmarks.

## 6. Snippet [CODE] (stdlib only)
```python
import json, statistics as st, sys
rows = json.load(open(sys.argv[1]))
def cut(key, f=lambda r: r.get(key)):
    g = {}
    for r in rows:
        if r.get("impressions") is not None and not r.get("immature"):
            g.setdefault(f(r), []).append(r["impressions"])
    for k, v in sorted(g.items(), key=lambda kv: -st.median(kv[1])):
        flag = "" if len(v) >= 3 else "  (insufficient n<3)"
        print(f"{key}={k}: n={len(v)} median={st.median(v):.0f} mean={st.mean(v):.0f}{flag}")
for k in ["format", "topic", "audience_scope", "hook_type", "weekday"]:
    cut(k); print()
cut("daytype", lambda r: "weekend" if r["weekday"] in ("Sat", "Sun") else "weekday")
```

## 7. Diagnosis document skeleton
```markdown
# LinkedIn performance diagnosis: <account>, <capture date>
## Dataset: n posts, date range, free analytics only, gaps (nulls)
## Headline: one sentence, the biggest cause with its cohort evidence and confidence
## Cohort tables (format | topic | audience | day | hour | hook | length | link) with n and medians
## Causes tested: cause | evidence for | evidence against | label (Proven/Inferred/Unknown)
## Platform trend vs account effect
## Changes for the next sprint (max 5): change | cohort evidence (n) | expected effect | how we will test it
## Unknowns and what data would resolve them
```
