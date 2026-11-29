# Playbooks: GTM operations and scaling (department 10)

Source map: Playbook A = MCK-PB-012 (5 phases, 20 steps). Playbook B = MCK-WF-020 (9 stages) with MCK-AG-025 operating instructions. Playbooks C, D, E are added. Agent roles are in `references/role-prompts.md`. Timings are defaults `(default)`.

## Playbook A: Scale the operating model (5 to 8 weeks to a target model, then phased with growth; from MCK-PB-012)
Use when: team, budget, channels or markets are about to grow (from a small informal team toward a structured one) or grew without review. Prerequisites: a stated growth plan for 6 to 18 months, access to structure, process, tools and budget, sponsor with authority to change them, willingness to document what lives in heads.

| Phase | Weeks | Steps | Owner | Gate |
|---|---|---|---|---|
| A1 Baseline | 1 to 2 | P1 current state: structure, the real core processes, tool stack and data flow, budget split; P4 7S baseline | Ops analyst agent; client head of GTM | Baseline signed as accurate by the people who do the work |
| A2 Future state | 2 to 3 | Translate growth into operational load (volume of requests, onboarding load, approval load); list what will not scale; list what will; P5 allocation and capacity by milestone | Ops analyst; strategist | First-to-break process named and evidenced |
| A3 Design | 3 to 5 | Structure (add a layer or role only where analysis shows need); process redesign and runbooks; governance (tiered approvals, deputies); tool decisions (P7) | Ops analyst; client heads | Target model validated with a sample of the team |
| A4 Sequence | 5 onward | Tie each change to a growth milestone ("new approval structure live before the next hire starts"); named owner each; communicate reason before effect; onboarding updated | Client sponsor; ops analyst | Roadmap has triggers, owners, success metrics |
| A5 Monitor | ongoing | Audit every 2 quarters (default); WF-020 for problems between audits; revisit when the growth plan changes | RevOps owner | Audit scheduled; baseline-to-future comparison updated |

Success metrics: frequency of the original problems vs baseline; time to onboard a new hire to productive output; output quality consistency; number of exceptions or workarounds reported as volume grows.
Failure points: redesign once and assume it holds; adding tools or approval layers pre-emptively; not validating with the people in the model; implementing everything at once; documentation treated as one-off.
Kill criteria: if the sponsor cannot approve structure or tool changes within the plan window, stop at the design deliverable and record the blocker.

## Playbook B: Operations improvement workflow (per problem, 2 to 6 weeks; from MCK-WF-020)
Trigger: recurring problem; team changed shape; audit findings to work through; scheduled health check.

| Stage | Procedure | Decision point / gate |
|---|---|---|
| 1 Scope and intake | State the problem with frequency and a concrete recent example; confirm with the person who raised it | Not specific = do not proceed |
| 2 Current-state mapping | Numbered steps: who, tool, handoff, approval, elapsed time (P1) | Undescribed steps are asked about, never filled |
| 3 Root cause | P3: five or more whys; fishbone for plural causes; compare to past fix attempts | No clear cause = collect more instances before continuing |
| 4 Structural check | P4: seven elements; flag new tensions | Significant new misalignment may widen scope: tell the problem owner |
| 5 Resourcing check | P5 if effort, budget or headcount is involved; say "not applicable" explicitly if not | Never silently skipped |
| 6 Solution design | Exact change: what changes, for whom, from when, which mechanism | "Improve communication" is rejected |
| 7 Validation | Name the people who do the work; one test question each; revise on material objection | Decision on a material objection belongs to the process owner |
| 8 Implementation plan | Ordered steps, named owners, dates, dependencies; review date no later than 90 days, success measure set now | Review date and measure written before launch |
| 9 Review | Compare the original measure to baseline; if not improved, treat the root cause as disproven and restart at stage 3 | Record outcome in the improvement record |
Final output: one record covering problem, root cause, checks, solution, validation, plan, review outcome (`90_retro/gtm-operations__improvement-record.md`). Next run starts from that record.

## Playbook C: Stack consolidation and integration (4 to 10 weeks)
Use when: P7 shows overlap, manual re-entry, or no system of record.

| Phase | Steps | Gate |
|---|---|---|
| C1 Inventory and needs | Tools, usage, cost, data held; needs as Must/Should/Could | Inventory complete; needs agreed |
| C2 Decide | KEEP/CONFIGURE/CONSOLIDATE/INTEGRATE/REPLACE/RETIRE/ADD per tool with TCO; decision memo; `[APPROVAL]` for any spend or change | Decision memo approved |
| C3 Design | System of record per object; integration specs; field mapping; error handling | Specs reviewed by owner; test plan written |
| C4 Build in sandbox | Configure; test on synthetic and a small real sample; reconcile counts | Test pass; rollback tested |
| C5 Parallel run | Run old and new together for one cycle (default 2 to 4 weeks) | Counts and outputs reconcile within tolerance |
| C6 Cut over and retire | Archive exports; revoke access; update runbooks and onboarding | Old tool read-only then retired after 30 days |
Success: fewer tools with no loss of capability; manual re-entry steps removed; integration failures detected within one day; cost vs plan.
Failure points: consolidation before process definition; skipping the parallel run; forgetting consent syncs; dropping history needed for attribution.

## Playbook D: Agent rollout (6 to 10 weeks per workflow)
Use when: P9 identifies a high-fit task.

| Phase | Steps | Gate |
|---|---|---|
| D1 Select | Score tasks (P9); choose one workflow with clear rules and cheap verification | Score thresholds met |
| D2 Document | Write the runbook as it is done by humans today; define success metric and baseline | Baseline captured |
| D3 Design | Tier, scope, tools and permissions, gate design, logs, kill switch, golden set (`automation-and-agents.md`) | Register entry complete |
| D4 Shadow | Agent produces, human acts; compare outputs on real volume for 2 weeks (default) | Go-live threshold met on golden set and shadow run |
| D5 Gate-live (A2) | Agent prepares batches; human approves exact batches; measure edit and error rates | Error rate within threshold for the stated run count |
| D6 Scope-live (A3, only for allowed task types) | Pre-approved bounded scope; weekly sample review | Sample defects below threshold for 4 consecutive weeks (default) |
| D7 Operate | Monthly golden-set rerun; cost vs value; incident process | Report in the operating review |
Success: time saved on the baseline process; defect rate; human edit rate; incidents (target zero critical); cost per run vs value.
Failure points: skipping shadow mode; widening scope without approval; missing injection tests; measuring messages sent instead of qualified outcomes.
Kill criteria: any critical incident (wrong contact, data leak, unapproved spend) pauses the automation until root cause and retest are complete.

## Playbook E: 30-day operating baseline for a small team (EXECUTE quick start)
Use when: team of up to about 8, informal operations, no documented process.
Week 1: single intake (a form feeding one board); weekly 30-minute planning and review rhythm; one owner per channel.
Week 2: RACI v1 and approval tiers T0 to T2 with named deputies; lifecycle stage definitions and lead handoff SLA; required source field.
Week 3: runbooks for the top 2 processes; field dictionary v1; tool inventory with owners and renewal dates; consent field check.
Week 4: dry-run the intake and approvals on 10 real requests; measure cycle time vs baseline; fix; capture capacity model v1; schedule first audit.
Gate: a new joiner can run one process from the runbook alone; baseline metrics recorded.
Failure points: building structure the team will bypass; no baseline; tools before runbooks.

## Cadence of the operating system (steady state)
- Weekly: ops review of queue age, SLA breaches, incidents, automation alerts (30 minutes).
- Monthly: hygiene run results, stack health, allocation vs plan, forecast of capacity.
- Quarterly: allocation review (`resource-allocation`), 7S check, automation golden-set rerun, onboarding doc review.
- Every two quarters (default): full audit via `references/audit.md`.
