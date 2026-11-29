# Partner and supply-chain mapping

Load in P2. Purpose: see who owns demand, who controls the contract, who delivers, and where an unknown newcomer can enter. The method is general: apply it to any services chain (training, IT services, consulting, staffing, logistics, public-sector programmes, corporate programmes).

## Roles in a services chain
| Role | Definition | Typical behaviour |
|---|---|---|
| Funder or end buyer | Owns the budget and the need | Issues a programme, tender or internal request |
| Main vendor (prime) | Holds the contract with the end buyer | Aggregates requirements; delivers part and outsources the rest |
| Aggregator or broker | Collects requirements from several buyers or vendors and redistributes | Posts requests in groups or portals; may take a fee or margin |
| Sub-vendor | Delivers under a main vendor or aggregator | Quotes per requirement; paid after the main vendor is paid |
| Delivery partner or freelancer pool | Individuals or small firms that execute | Capacity supplier |
| Referrer or influencer | Recommends vendors without contracting | Trusted advisor, alumnus, association |
| Platform or marketplace | Provides the venue | Fees and rules |
| Competitor | Sells the same thing | Direct or indirect |
One organization may play multiple roles; record each role per engagement context.

## Mapping procedure
1. **Start from a known buyer need or a requirement you saw** (a posted requirement, a tender, a customer request). Trace upstream: who issued it, on whose behalf, who pays.
2. **Trace downstream:** who actually delivers, who selects, and how long payment takes.
3. **Record each node** in the node table (below) with source and confidence (Confirmed, Likely, Unverified).
4. **Record each edge:** relationship type (contracts with, subcontracts to, refers to, competes with), what flows (requirements, money, leads), frequency, and terms if known.
5. **Identify decision rights:** who chooses sub-vendors, by what criteria (price, track record, speed, availability, relationship), and how they onboard (empanelment, vendor form, trial project).
6. **Find the choke points:** nodes that most requirements pass through, or that decide vendor lists.
7. **Rank entry paths** by access, margin, repeat volume, payment risk, brand value and effort.
8. **Find the shortest credible path to the end buyer** and decide whether to stay a sub-vendor, become a main vendor, or build direct demand over time.
9. **Plan validation:** list the hypotheses to test through conversations the human leads; update the map with the answers.

## Node record (JSON, `ecosystem-map.json`)
```json
{
  "id": "slug",
  "name": "Org or alias (use pseudonyms in shared artifacts if the client requires)",
  "role": ["main_vendor","aggregator"],
  "segment": "string",
  "geography": "string",
  "requirement_types": ["short training programmes"],
  "volume_signal": "frequency or size evidence",
  "how_requirements_arrive": "tender|group|direct|portal",
  "vendor_selection": "criteria and process, if known",
  "onboarding": "empanelment steps, if known",
  "payment_terms_signal": "days or unknown",
  "upstream": ["node-id"],
  "downstream": ["node-id"],
  "sources": [{"url_or_note":"","date":"","confidence":"Confirmed|Likely|Unverified"}],
  "risks": [],
  "status": "identified|researched|qualified|drafted|approved|attempted|sent|verified|replied|completed", "exception": "on_hold|blocked|disqualified|cancelled (optional)"
}
```

## Mapping output (`ecosystem-map.md`)
1. Chain diagram (text: A -> B -> C with money flow arrows and fees if known).
2. Node table sorted by priority.
3. Choke points and entry paths ranked with reasons.
4. Money flow analysis: who pays whom, typical margins or fees (only if sourced), payment delays.
5. Risks: single-main-vendor dependence, margin squeeze, payment risk, reputation, conflict of interest.
6. Hypotheses and validation plan.
7. Recommended next actions with owners and dates.

## Source guidance
Public tender and procurement pages, vendor empanelment notices, partner or vendor pages, annual reports (supplier discussions), job posts for vendor management, industry bulletins, conference programs, public posts requesting vendors, and conversations the client records with consent. Never publish third parties' private chats or personal contact details in deliverables; summarise patterns and use organization names with the client's permission. Messaging groups the client has legitimately joined: use only information shared in the group for its stated purpose; do not scrape or export member lists; ask before naming individuals.

## Quality checks
- Each money flow is labelled Proven, Inferred or Unknown.
- No node is described from rumor alone; unverified items go on the validation list.
- Entry path ranking uses stated criteria and weights.
- Sensitive details (fees, private chat content) are limited to the client's internal files.
- The map date is stamped; refresh every quarter or when the market shifts.

## Prioritisation of nodes (score 1 to 5 each; weights default)
Volume of requirements (25) · access ease (20) · margin potential (15) · payment reliability (15) · repeat demand (15) · strategic value, such as ability to reach end buyers (10). Total up to 100 after weighting; approach the top few first.
