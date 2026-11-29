# Scoring model: 0–4 scale, evidence caps, aggregation

Load this before scoring any dimension, in quick-scan or full mode. It is the single scale for every department audit in GTM-OS. Department files (`<dept>/references/audit.md`) supply the dimensions and their specific anchors; this file supplies the level semantics, the evidence rules, the arithmetic and the record format.

## 1. The scale (canonical)

| Level | Name | Generic anchor | Observable test (all must hold) |
|---|---|---|---|
| 0 | Absent | The practice does not exist. | Client confirms there is no artifact, owner or routine, or an outside-in check shows none. |
| 1 | Ad hoc | Happens sometimes; depends on individuals; undocumented. | Someone can describe a past instance, but no written standard exists, or two people describe it differently. |
| 2 | Defined | A written standard or artifact exists but is stale, unvalidated or not consistently followed. | The artifact can be named or produced, and at least one holds: older than its refresh window; never checked against real data; bypassed under pressure. |
| 3 | Managed | Documented, current, owned, followed, reviewed on a cadence, used in decisions. | Artifact is inside its refresh window, has one named owner, and there is at least one dated instance of it being used to make a decision in the last cadence window. |
| 4 | Optimized | Managed, plus measured and improved from evidence over time. | Data covers at least two review cycles, and a documented change was made because of what the data showed. |

Refresh windows (defaults, override in the charter): strategy, market sizing, ICP, positioning: 6 months. Plans, calendars, campaign templates: 1 quarter. Operating reports, dashboards, pipeline reviews: 1 month.

Department anchors in `<dept>/references/audit.md` must specialize these levels, never contradict them. If a department anchor conflicts with this table (for example it calls "documented but unvalidated" level 3), apply this table and log the conflict in the diagnostic's open issues.

## 2. Evidence grades and score caps

Grade every answer before scoring it. The score can never exceed the cap of its evidence grade.

| Grade | What counts | Cap |
|---|---|---|
| E0 Unknown | No answer, "not sure", or the question was never asked. | Unscored (not 0). |
| E1 Generic self-report | "Yes, we do that" with no specifics. | 1 |
| E2 Specific self-report or outside-in observation | Names the artifact plus its owner, date or a figure; or a second function independently describes it the same way; or the agent observed a public asset (website, profile, posts, job ads) in this session. | 2 |
| E3 Artifact inspected with evidence of use | The agent saw the artifact in this session (file, dashboard, CRM view, live asset) AND a dated instance of use inside the refresh window. Artifact seen without use evidence stays at cap 2. | 3 |
| E4 System or outcome data over time | Data spanning at least two cycles showing the practice is measured, plus a documented change made because of it. | 4 |

Rules:
1. A score of 0 needs at least E1 (the client says it does not exist) or an E2 outside-in observation of absence. Silence is E0, never 0.
2. Record the evidence reference for every scored dimension: document name and date, URL fetched, file path in `10_context/inputs/`, or "verbal: <role>, <date>". Never record a private person's name; use the role.
3. Self-reported figures stay labeled `self-reported` everywhere they appear, including the heatmap and findings.
4. If the client supplies evidence that contradicts their own answer, score the evidence and log the contradiction as a finding candidate.

## 3. Scoring procedure for one dimension

1. Read the dimension's "what good looks like", "evidence" and anchors in the department `<dept>/references/audit.md`.
2. Collect the listed evidence: from the data room first, then outside-in research, then `[ASK]` in the batched round.
3. Assign the evidence grade (section 2).
4. Pick the highest level whose observable test fully holds. If torn between two levels, take the lower one and write why.
5. Apply the cap: `assessed = min(level, cap(grade))`. If the cap lowered the score, record `claimed_level` too.
6. Write a one-line rationale that cites the anchor wording and the evidence reference.
7. Record red flags from the department's `## Red flags` list that the evidence triggers.

## 4. Unknown, Absent and Not applicable

| State | When | Effect |
|---|---|---|
| Unscored (E0) | No evidence either way. | Excluded from the mean; lowers coverage and confidence; added to the data request. |
| 0 Absent | Absence confirmed. | Included in the mean; drives the floor rule. |
| N/A | Excluded by a recorded charter decision (for example "no paid media by policy"). | Excluded from mean and coverage. Absence caused by neglect is 0, not N/A. |

## 5. Client self-score and calibration

1. Optional: ask the client for their own 0–4 score per department (quick-scan) or per dimension (full mode). Record it as `client_self_score`.
2. Never overwrite the assessed score with the self-score, or the reverse.
3. Calibration gap = `client_self_score − assessed`. If the absolute gap is 2 or more on any department, raise a "perception gap" finding: Medium priority by default, High if the department is a binding constraint.
4. Inter-rater check (full mode): a second scorer, `[SUBAGENT:qa-red-team]`, independently re-scores 5 random dimensions (default) plus every dimension in the binding-constraint departments, using only the evidence register. Any disagreement greater than 1 level: reconcile against the anchor text, record the final reasoning, and log the disagreement.

## 6. Aggregation

Notation: scored dimensions `s_i` (0–4), weights `w_i` from `<dept>/references/audit.md` if given, otherwise equal.

1. Department mean: `m = Σ(w_i × s_i) / Σ w_i` over scored dimensions.
2. Weakest dimension: `w_min = min(s_i)`.
3. Floor rule (weakest link): `D = min(m, w_min + 1.0)`. One absent dimension holds the whole department down, because a gap in one practice (for example no owner) undoes the others.
4. Department rule: apply the department file's own `## Maturity levels` rule exactly as written (its caps, foundation dimensions or lowest-dimension rule) and record the resulting level name as `dept_rule_level`. Map that name to a band with §7. If that band is lower than the band of `D`, set `D` to the top of the lower band (for example Developing gives 1.9) and note "capped by <department rule>". The stricter rule always wins.
5. Round `D` to one decimal. Report `m`, `w_min`, the weakest dimension's name and any department-rule cap beside `D` so readers see why.
6. Coverage: `scored dimensions / applicable dimensions`. If coverage is below 0.5, mark `D` as provisional (shown in square brackets) and add the missing dimensions to the data request.
7. Confidence:
   - High: coverage ≥ 0.8 and at least half of scored dimensions at E3 or E4.
   - Medium: coverage ≥ 0.5 and at least half of scored dimensions at E2 or above.
   - Low: anything else, and every quick-scan result.
8. GTM index (headline, optional): impact-weighted mean of department scores, using the weights in `gtm-diagnostic/references/heatmap-and-prioritization.md` §4. Always show it beside the revenue-path floor (the lowest `D` among departments 01, 03, 04, 06, 08). Never show the index alone.

## 7. Maturity bands (for `D` and the GTM index)

Dimension scores use the level names in §1 (Absent … Optimized). Department scores and the index use these band names, the same ones the department `<dept>/references/audit.md` files use:

| Range of `D` | Band |
|---|---|
| 0.0–0.9 | M1 Ad hoc |
| 1.0–1.9 | M2 Developing |
| 2.0–2.9 | M3 Established |
| 3.0–3.5 | M4 Advanced |
| 3.6–4.0 | M5 Leading (also requires no scored dimension below 3) |

## 8. Normalizing department audit files and legacy scores

| Source | Conversion |
|---|---|
| 0–4 anchors in `<dept>/references/audit.md` (expected) | Use as is. Department anchor wording ("defined but inconsistent", "followed and reviewed") specializes §1 levels 2 and 3. |
| Department maturity level names | Map by name to the §7 bands: Ad hoc → M1, Developing → M2, Established → M3, Advanced → M4, Leading → M5. |
| 1–5 scale (founder's Notion audits MCK-AU-001…010, or an `<dept>/references/audit.md` written on 1–5) | `score_0to4 = score_1to5 − 1`. Notion overall labels map by name as above, but re-derive the band from dimension scores; never copy a label across. |
| Missing `<dept>/references/audit.md` for a department | Score that department from its quick-scan questions only, mark confidence Low, and report the missing file as an open issue. |

## 9. Stage-appropriate targets

Gaps are measured against a target, not against perfection. Pick the client's stage from the profile; if unknown, ask once with a recommended answer.

- S1 Founder-led: no repeatable acquisition channel yet.
- S2 Building repeatability: one or two channels work; first dedicated GTM hires.
- S3 Scaling: several teams or channels; real budget allocation decisions.
- S4 Mature: multiple segments, products or regions.

| Department | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| 01 GTM strategy | 2 | 3 | 3 | 4 |
| 02 Market intelligence | 1 | 2 | 3 | 3 |
| 03 Customer research | 2 | 3 | 3 | 4 |
| 04 Positioning and messaging | 2 | 3 | 3 | 4 |
| 05 Content and thought leadership | 1 | 2 | 3 | 3 |
| 06 Demand generation | 2 | 3 | 3 | 4 |
| 07 Campaigns and launches | 1 | 2 | 3 | 3 |
| 08 Conversion and retention | 2 | 3 | 3 | 4 |
| 09 Analytics and ROI | 1 | 2 | 3 | 4 |
| 10 GTM operations | 1 | 2 | 3 | 3 |

All targets are defaults. The engagement objective may raise a department's target (market entry raises 02 to at least 3; a launch raises 07 to at least 2). Record every override in `00_engagement/decisions.md`.

## 10. Score record (one JSON object per dimension in `30_analysis/gtm-diagnostic__scores.json`)

```json
{
  "department": "03",
  "skill": "customer-research",
  "dimension": "ICP validation",
  "mode": "full",
  "claimed_level": 3,
  "evidence_grade": "E2",
  "assessed": 2,
  "client_self_score": 3,
  "evidence_refs": ["10_context/inputs/icp-v2.pdf (dated 2025-11)", "verbal: Head of Sales, 2026-11-20"],
  "rationale": "Written ICP exists (anchor 2) but last revised 12 months ago, outside the 6-month window; no check against lost deals.",
  "red_flags": ["ICP older than refresh window"],
  "label": "Proven",
  "scored_by": "engagement-lead",
  "rescored_by": null,
  "date": "YYYY-MM-DD"
}
```

Department roll-up record: `{department, D, mean, weakest, weakest_dimension, coverage, confidence, target, gap, provisional}`.

## 11. Worked example (Illustrative; fictional company "Halden Ledger", stage S2)

Department 06, four dimensions:

| Dimension | Level | Grade | Assessed |
|---|---|---|---|
| Lead definitions shared with sales | 3 | E3 (definitions doc seen; last week's pipeline review uses them) | 3 |
| Channel mix chosen on evidence | 2 | E2 (client names a channel review dated last quarter) | 2 |
| Handoff SLA tracked | 3 claimed | E1 ("we follow up fast") | 1 |
| Funnel design documented | 0 | E1 (client confirms none) | 0 |

`m = 1.5`, `w_min = 0`, `D = min(1.5, 1.0) = 1.0` (M2 Developing; the department file's own cap "Developing if D1 is 1 or lower" does not bite because D1 here is 3). Coverage 4/4, half at E2 or above: confidence Medium. Target S2 = 3, gap 2.0. The SLA claim goes on the "claims to verify" list.

## 12. Scoring failure modes

| Symptom | Likely cause | Recovery |
|---|---|---|
| Every department scores 2–3 | Anchors not read; scorer splits the difference | Re-score with the observable tests; take the lower level when torn. |
| Scores above the evidence | Caps skipped | Recompute `min(level, cap)`; show `claimed_level`. |
| Zeros for unanswered questions | Unknown treated as Absent | Change to unscored; add to the data request. |
| Different scorers, different numbers | No calibration | Run the inter-rater check in §5. |
| Self-score copied into assessed | Deference to the client | Restore the assessed score; record the calibration gap. |
