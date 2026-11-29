# Search strategy and qualification rubric

Load at P2-P4.

## 1. Rules
1. Account-based first: research priority organisations, then search inside them. In one past run the account-based pass put 13 of 14 people in Tier A/B, against 36 of 65 from keyword search (field notes, Oct-Nov 2026; one engagement, not a benchmark).
2. Simple strings of 2-4 words. Never boolean operators, OR lists or long quoted strings: they return nothing. Start generic, narrow a little at a time.
3. Log every string with its outcome (count, quality, keep/drop). Learn from failures: change one element at a time.
4. Use free search and free filters only. Do not use Sales Navigator, Premium search filters or paid lead tools. A filter that shows a Premium label is a Premium feature.
5. Guest-mode (signed-out) job and people search works for a few queries and then hits a 429 or authwall. It needs a signed-in browser session. When it blocks, stop; do not rotate sessions or networks.
6. Human pace: one search at a time, read the results, no automated paging loops.

## 2. Search ladder
| Step | String pattern | Example (illustrative) | Stop when |
|---|---|---|---|
| 1. Account + role | `<org> <role>` | "Acme Foundation programme manager" | the org's relevant people are listed |
| 2. Account + function | `<org> partnerships`, `<org> CSR`, `<org> skilling` | "Acme Foundation partnerships" | decision-makers found |
| 3. Account + head | `<org> head`, `<org> director` | "Acme Foundation director" | head-level people found |
| 4. Role + domain + city | `<role> <domain> <city>` | "CSR manager education Hyderabad" | gap filled |
| 5. Role + domain | `<role> <domain>` | "partnerships skilling" | only if still short |
Narrowing: add one word at a time (city, then seniority). If a string returns zero, drop the last word, not rewrite everything.

## 3. Qualification rubric (default weights; override from the client profile)
| Dimension | Points | Scoring guide |
|---|---|---|
| ICP fit | 25 | Role and organisation match the target segment: 25 exact; 15 adjacent; 5 weak; 0 none. |
| Authority | 20 | Decides or influences partners and budgets: head, director, lead, programme manager, founder: 20; manager: 12; individual contributor: 5. |
| Need or trigger | 20 | Runs programmes that need the client's service; new role; expansion; tender or call for partners: 20 strong, 10 plausible, 0 none seen. |
| Geography | 15 | Inside the client's target geography: 15; reaches it via a national programme: 10; outside: 0. |
| Reachability | 10 | Connect available, mutual connections, active profile (recent activity): 10; partly: 5; none: 0. |
| Strategic value | 10 | Ecosystem node who refers others, repeatable revenue, brand value: 10 / 5 / 0. |
| Penalties | up to -25 | Weak or unclear current role -10; sustainability-only or off-segment programme -10; inactive profile -5. |
Tiers: A at or above 75; B 60-74; C below 60 (hold). Every score needs a one-line reason that cites evidence.

## 4. Hard disqualifiers (apply before scoring)
- Client exclusion rules (for example government-affiliated departments, public-sector bodies, officials). Client-specific rules live in `profiles/`; when unsure mark `borderline` and ask.
- Already 1st degree, Pending, or contacted earlier (check logs).
- Competitor sales staff with no buying role.
- Students, and anyone without verifiable current role.
- Anyone whose evidence you cannot read (no headline, no activity): hold.

## 5. Wave design
- Wave 1: top-tier people at the top accounts, one per organisation (default). Reserve 15-20 percent extra names for replacements when someone fails verification.
- Wave 2: second contact at accounts that accepted or replied; keyword gap-fill.
- Never run a second wave before wave 1's day-7 acceptance read unless approved.

## 6. Search log format (jsonl)
```json
{"at":"2026-12-01T10:05:00+05:30","string":"Acme Foundation partnerships","method":"account-based","results_seen":10,"rows_kept":3,"quality":"good","note":"head of partnerships found"}
```
Quality: good / mixed / poor / zero. Retro: yield (rows kept per search) by method.
