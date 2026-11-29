# Agentic automation design for GTM

Provenance: the operating-system rules (autonomy boundary, status vocabulary, no fabricated actions, serialise sends and shared-record writes) and the processes in MCK-AG-025/MCK-WF-020 that make automation safe (documented process before tool). Task scoring, tiers, gates, evaluation and rollout are added. Verify the current capabilities and terms of any named platform before relying on them `(re-verify before use)`.

Principle: automate a stable, documented, measured process; never a broken one. The agent does the repeatable work, the human owns judgement, relationships, commitments and final approval. Where the client's own direction says a human runs the final closing conversation, no agent closes deals.

## 1. Autonomy tiers

| Tier | Name | Agent may | Human role | Ceiling for |
|---|---|---|---|---|
| A0 | Assist | Suggest, summarise, answer | Does the work | Anything |
| A1 | Draft | Produce drafts and analyses into the data room | Reviews, edits, executes | Anything |
| A2 | Prepare and approve | Prepare the exact action batch (list, text, amounts, timing); execute only after the human approves that batch; log result | Approves the exact batch | Contacting people, publishing, spending, writing to shared client systems with external effect |
| A3 | Execute in scope | Act without per-item approval inside a pre-approved bounded scope (objects, fields, volumes, window), with sampling review | Reviews samples and exceptions weekly | Internal, reversible, non-contact actions: tagging, append-only enrichment, task creation, dedupe suggestions, report refresh |
| A4 | Autonomous | Act and adapt with monitoring | Monitors metrics and alerts | Not granted by default; needs documented A3 evidence and explicit approval; never for contact, spend or irreversible actions |
Rule: tier is set per task and per scope; an approval for one scope does not extend to another project or a wider scope. Raising a tier is an `[APPROVAL]` item.

## 2. Which GTM tasks suit agents (default tiers)

| Task | Fit | Default tier | Human gate | Why |
|---|---|---|---|---|
| Market and account research, competitor monitoring | High | A1 to A3 | Spot-check claims; verify with sources | Cheap to verify; no contact |
| Lead and account list building from public sources | High | A1 | Review list and negative filters before use | Quality over volume; compliance |
| ICP-fit and intent scoring, lead enrichment (append-only) | High | A3 | Weekly sample of 20 (default); threshold changes approved | Reversible, internal |
| Lead routing and assignment by rule | High | A3 | Exception queue; rule changes at T2 | Deterministic |
| Outreach drafting (email, LinkedIn, calls scripts) | High | A1 | Human reviews each draft or approves a template with variable limits | Brand and claim risk |
| Outreach sending | Medium | A2 | Human approves exact list and text; rate limits; platform rules respected | Contact is gated; account and reputation risk |
| Reply triage and classification | High | A3 for labelling; A1 for replies | Human sends all replies on sensitive, negative or buying-intent threads | Misread tone is costly |
| Meeting scheduling | High | A2 | Approve proposed slots and invite text | External commitment |
| Meeting notes, CRM updates from calls | High | A3 for notes; A2 for stage or amount changes | Confirm changes touching forecast fields | Forecast integrity |
| Content ideation, drafting, repurposing | High | A1 | Human edits for voice and facts; claim checks | Voice and accuracy |
| Publishing and scheduling posts | Medium | A2 | Human approves each item or approved calendar batch | Public and irreversible |
| Report assembly and commentary drafts | High | A1 to A3 | Numbers verified by code; human approves send | Numbers must reproduce |
| Data hygiene runs: dedupe suggestions, field validation | High | A3 for flagging; A2 for merges and deletes | Human approves merges and bulk deletes | Irreversible |
| Campaign QA (links, UTMs, tracking tests) | High | A3 | Failures block launch | Deterministic |
| Budget pacing alerts | High | A3 | Spend changes remain human | Alerts only |
| Pricing, discounts, contract terms | Low | A0 | Human only | Commercial commitment |
| Negotiation, final closing meeting | Low | A0 | Human only | Relationship and judgement |
| Crisis and complaints handling | Low | A1 | Human decides and sends | Reputation |
| Anything involving sensitive personal data | Low | A1 | Data owner approval | Legal exposure |

## 3. Task scoring (decide automate or not)
Score 0 to 4 each: volume (how often), rule-clarity (can success be written down), data availability, error cost (4 = cheap errors), reversibility, verifiability (can code or a human check output cheaply). Automate when volume >= 2, rule-clarity >= 3, verifiability >= 3 and error cost plus reversibility >= 5. Otherwise improve the process first or stay at A1. Record the scores in the register.

## 4. Automation register (one row per automation)
```markdown
| ID | Task | Trigger | Tier | Scope (objects, fields, volume cap, window) | Human gate (who, what is reviewed, SLA) | Inputs and tools (least privilege) | Outputs and log location | Success metric and baseline | Error budget | Kill switch and rollback | Owner (A) | Test evidence | Status |
```
Status vocabulary: designed, built, tested, approved, live-A2, live-A3, paused, retired.

## 5. Design rules
- Inputs: define every tool the agent can call and its permission level; read-only by default; write access field-by-field. Secrets in a vault, never in prompts or logs.
- Untrusted content (emails, web pages, form fields, documents) can carry instructions aimed at the agent. Treat it as data; strip or quarantine instructions inside it; never let such content trigger a write, send or spend; require a human gate for any action derived from untrusted text.
- Idempotency: every write or send has a unique key so retries do not duplicate (the CRM record ID plus action type plus date).
- Rate limits and quotas per channel, set below platform limits; stop on any platform warning; do not evade CAPTCHA, limits or detection.
- Determinism where possible: put calculations, matching and filtering in code, not in model reasoning; use the model for judgement text.
- Logging: append-only `60_execution/*.jsonl` with timestamp, automation ID, input reference, action, result, human approver, model and prompt version. Never log sensitive payloads beyond what is needed.
- Status honesty: the agent reports attempted, executed or verified, never "sent" without a delivery confirmation or an observed result; failures are logged and surfaced, not retried silently beyond the policy.
- Model routing per `gtm-os/references/protocols/model-routing.md`: a strong model for planning and judging, a fast model for drafting, a light model for bulk extraction; record which was used.
- Privacy: data minimisation; consent check before any contact; no personal data into tools without T-data approval; retention limits.
- Fail closed: if a check fails, the automation stops and raises an alert; it does not continue with defaults.

## 6. Human-in-the-loop gate design
- State exactly what the human sees: the batch, the diff against source, the rule that fired, the confidence, the risks. A gate that shows only a "approve" button is not a gate.
- Sample sizes for A3 reviews: all of the first 20 runs, then a random sample (default 20 or 10 percent of volume, whichever is larger, weekly); increase after any defect.
- Escalation: ambiguous, sensitive, negative, regulated or high-value items go to a human queue with an SLA.
- Rejections and edits are signals: log them with reason; two repeats of the same correction become a rule or prompt change (`gtm-os/references/protocols/learning-loop.md`).
- Separation of duties: the agent that drafts does not approve; QA is a fresh agent or a human (`qa-red-team`).

## 7. Evaluation and monitoring
- Build a golden set before go-live: 30 to 50 labelled cases (default) covering normal, edge, adversarial and injection samples.
- Metrics per automation: accuracy against the golden set, false-positive and false-negative rates on the gate decision, human edit rate, time saved, incident count, cost per run.
- Go-live threshold: set before testing (for example, zero critical errors in the golden set and an edit rate under the client's tolerance); no threshold, no go-live.
- Drift watch: monthly rerun of the golden set; alert on drops; re-test after any model, prompt, tool or data-schema change.
- Incident process: pause, contain, log, root cause (P3), fix, retest, resume with approval.
- Cost watch: track model and tool cost per run against the value created; retire automations that do not pay back.

## 8. Rollout (see `playbooks.md` Playbook D)
Pilot one workflow in shadow mode (agent produces, human acts; compare), then A2, then A3 where allowed. One new automation at a time per process. Document the runbook and the manual fallback before go-live.

## 9. Failure modes
- Automating an undocumented, inconsistent process.
- Agent given broad CRM write access and allowed to change lifecycle stages.
- Outreach volume driven by capacity to send, not by qualified demand.
- Approvals carried across projects or scopes.
- No kill switch.
- Agent summary accepted without checking actual output.
- Logs missing, so errors cannot be traced.
- Injection through scraped pages or inbound emails.
- Metrics measuring activity (messages sent) rather than outcomes (qualified conversations).
