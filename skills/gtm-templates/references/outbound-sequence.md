---
id: outbound-sequence
title: Outbound sequence
kind: template
use_when: "Specify a multi-touch, multi-channel outreach cadence for one segment, with copy, exit rules, tests and compliance basis, for QA and approval."
inputs: [segment-definition, signal, brief, value-proposition, compliance-decision]
outputs: [sequence-spec]
related: [outbound-sequences, account-research-prospecting, connection-note, experiment-brief]
notion_ids: []
---

# Outbound sequence

## Purpose
One sequence spec per segment and signal. It lets QA verify copy and compliance, lets the approver see the exact text, and lets the log tie results to variants.

## Fields
| Field | Type | Rule |
|---|---|---|
| sequence_id | text | slug plus version |
| segment_and_signal | text | Who and why now |
| objective | text | Qualified opportunities, not sends |
| channels | list | Only lawful channels per recipient |
| personalisation_tier | enum 1/2/3 | Per `outbound-sequences/references/personalisation-tiers.md` |
| touches | table | touch (integer), send_after_days, channel, purpose, subject, text, ask, variant (maps to `message.schema.json`) |
| exit_rules | list | Reply, opt-out, bounce, role change, booked |
| volume_caps | text | Per mailbox per day, per account |
| ab_test | block | Hypothesis, variable, metric, sample, stop rule |
| compliance_basis | block | Jurisdiction, basis, identification, opt-out text |
| qa_scores | table | Per `outbound-sequences` rubric |
| approval | block | Approver, list hash, text hash, date |

## Completion rules
- One ask per touch; first email under 120 words (default); subject under 6 words.
- No unsourced personal claims; no invented proof (use placeholders).
- Opt-out and identity present where required.
- Every merge field has a verified source; render test passed.
- Exit rules cover reply, unsubscribe, bounce.
- Approved text equals sent text (hash).

## Blank
```markdown
# Sequence: <id>
Segment / signal / objective:
Channels and lawful basis:
Personalisation tier:
Caps:
| Touch | Day | Channel | Purpose | Subject | Body | Ask | Variant |
Exit rules:
A/B test: hypothesis | variable | metric | sample | stop rule
Compliance block (identity, address, opt-out, notice):
QA scores:
Approval: <name> | <list hash> | <text hash> | <date>
```

## Worked example
Illustrative (fictional segment "mid-size food manufacturers opening new plants"):
```markdown
Signal: new facility announced within 60 days (source in brief)
| 1 | D0 | email | open | new plant, ramp plans? | "Hi {first_name}, I saw {company} opened {facility} in {month}. Teams opening plants often face a supervisor ramp backlog. We run short on-site ramp sprints. Is this on your plan for the half? {sender}, {company_sender}. Reply 'stop' to opt out." | question | A |
| 2 | D5 | email | value | one idea for ramp | [short useful note, no ask beyond a reply] | optional | A |
| 3 | D12 | email | break-up | closing the loop | [two lines] | none | A |
Exit: reply, opt-out, bounce, role change.
```
Fictional content; the copy is a sketch, not for reuse.

## AI fill prompt
```
Draft the sequence spec for the segment and signal given, using only the brief's sourced facts and the approved value proposition. Keep touch 1 under 120 words with one ask. Include identity and opt-out text appropriate to the stated jurisdiction. Add [PLACEHOLDER: real proof] where proof is missing. Propose one A/B test with one variable. Output the markdown spec and a list of merge fields with their data sources.
```
