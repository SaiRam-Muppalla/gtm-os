---
name: linkedin-presence
description: >-
  Audits and improves a founder's LinkedIn profile and a company page so headline, About, Featured, banner, experience and services match the topics the account posts about and the ICP it targets. Produces a scored consistency audit, approved copy for each section, a company-page setup spec, and verified on-screen changes made one at a time. Use when asked to "optimise my LinkedIn profile", "fix my headline and About", "set up a company page", "align profile with my posts", "audit LinkedIn presence", or before a content sprint or outreach wave. Free features only; every change is approved before it is made.
metadata:
  version: "1.0.0"
  modes: "consult, execute"
---

# LinkedIn Presence

Mission: make the profile and company page say the same true thing as the posts and the outreach, in the words the ICP searches and trusts.

## Use when
- A profile or company page is weak, stale, inconsistent or being set up.
- A content sprint (`linkedin-content-engine`) or outreach wave (`linkedin-prospecting`) is about to start: prospects and the ranking system both read the profile.
- A post-performance diagnosis shows topic drift between posts and profile.

## Do not use when
- Writing posts or analysing post metrics: use `linkedin-content-engine`.
- Finding or contacting people: use `linkedin-prospecting`.
- Positioning itself is undefined: run `positioning-messaging` first and bring its output.
- Paid page features (ads, Premium page tiers, promoted content, paid job posts, verification purchases): out of scope by guardrail.

## Hard guardrails
1. No Premium or paid feature by default (Premium profile, custom-button upsells, paid page tiers, ads, Boost, job promotion). Any request to use one needs a second, separate confirmation. Anything carrying a Premium label is Premium.
2. Every profile or page change is approved before it is made: exact new text, and the section it replaces. Edits made without approval are a failure to be reported.
3. No CAPTCHA, login-wall or rate-limit bypass; stop on any prompt of that kind.
4. No invented facts: no fake titles, employers, numbers, clients, logos, awards, testimonials, certifications or traction. Use marked placeholders (`[CLIENT TO SUPPLY: ...]`) and ask. The founder's personal track record is not the company's.
5. One change at a time, verified on screen, logged, with the before text saved so it can be restored.
6. Do not use a mislabelled post type or any trick to borrow reach. Do not buy or fake followers, endorsements or recommendations.

## Inputs
| Input | Required | Source | If missing |
|---|---|---|---|
| Profile URL and company page URL (if any) | yes | ask | Stop: ask. |
| ICP, offer and positioning | yes | `profile`, `prior-artifact:40_strategy/positioning-messaging__*` | Ask; or run `positioning-messaging`; label assumptions. |
| Topics the account posts or will post about (3-4) | yes | `prior-artifact:40_strategy/linkedin-content-engine__sprint-plan.md`, ask | Derive from the ICP and confirm. |
| True credentials, proof points, permitted logos | yes | ask | Placeholders; never invent. |
| Voice samples | yes | ask, `prior-artifact:10_context/linkedin-voice-kit.md` | Ask. |
| Signed-in browser session (view and edit) | for P1, P5 | [BROWSER] | Ask the owner to sign in. Without it, deliver copy and click-by-click steps for the owner. |
| Brand assets (logo, banner, photo) | for visuals | ask | Specify requirements; do not generate fake photos or logos. |

## Modes
- CONSULT (default): P1-P4, audit and recommendations, copy options.
- EXECUTE: P5-P6 after approval of the exact copy; the agent edits on screen one section at a time, or hands step-by-step instructions to the owner.

## Procedures

### P1. Capture the current state [BROWSER]
**Goal:** a faithful snapshot of what is live.
**Steps**
1. Open the profile (and the page) in view mode; capture, as text: banner and photo description, name, headline, location, About, Featured items, Experience entries (title, company, dates, description), Skills (top 5), Services section if present, Recommendations count, custom URL, contact settings, creator-mode topics if shown, and the page's tagline, About, specialities, website, logo, banner, CTA button, posts.
2. Save as `20_research/linkedin-presence__current-state.md` with the capture date. Take screenshots.
3. Note any Premium label seen; do not click it.
**Gate:** every section above is captured or marked "not present".

### P2. Consistency audit
**Goal:** a scored gap list.
**Steps**
1. Load `references/consistency-audit.md`. [ASK] none unless inputs missing.
2. Compare the profile with: the ICP and positioning, the topics list, the last 20 posts (from the content engine's dataset), the outreach notes.
3. Score each dimension 0-4 with evidence quotes from the current state; compute the total; list top gaps by impact.
**Artifact:** `30_analysis/linkedin-presence__consistency-audit.md`.
**Gate:** every dimension has a score, quoted evidence and a fix; no score without evidence.

### P3. Target design
**Goal:** the intended profile in one page.
**Steps**
1. Write the positioning line: who we help, with what, proof. Pick 3-4 topics shared by posts, headline and About.
2. List the keywords the ICP uses (from `customer-research` or [WEB_SEARCH] on how they describe the problem; label sources) and map each to a section.
3. Decide the Featured set: 3 items maximum, each tied to a topic and to a next step.
**Artifact:** `40_strategy/linkedin-presence__target-design.md`.
**Gate:** each section's job is stated; every keyword has a home; claims list is supplied or placeholdered.

### P4. Draft the copy
**Goal:** approved-ready text per section.
**Steps**
1. Load `references/profile-optimization.md` (and `references/company-page.md` for a page). Draft: headline (2 options), About (2 options), Featured plan, experience bullets, services descriptions, banner brief, photo guidance.
2. [SUBAGENT:copywriter] drafts; [SUBAGENT:qa-red-team] fact-checks every claim against supplied facts and checks voice and character limits (use the limits shown in the editor; third-party limits in the reference are hints).
3. Remove AI tells (`linkedin-content-engine/references/voice-and-humanizing.md`).
**Artifact:** `50_assets/linkedin-presence__copy-options.md`.
**Gate:** 0 unsupported claims; each section fits the editor's limit; voice matches the client.

### P5. Approve, then change one section at a time [APPROVAL] [BROWSER]
**Goal:** the live profile matches the approved copy.
**Steps**
1. [APPROVAL] Present a before/after table per section with the exact new text and the reason, ordered by impact. Record the yes per section in `00_engagement/approvals.md`.
2. For each approved section: save the current text to the change log, open the editor, replace with the approved text exactly, save, reload the page, and compare the live text with the approved text. Screenshot.
3. Do banner, photo and custom URL only with the owner-supplied asset; never use generated faces or invented logos.
4. Stop on any Premium label, paywall, CAPTCHA or rate prompt.
**Artifact:** `60_execution/linkedin-presence__change-log.jsonl` (section, before, after, approved_by, verified on screen yes/no, time).
**Gate:** each change is `verified` by reload and comparison; no change without a recorded approval.

### P6. Verify and set review dates
**Goal:** the new state is confirmed and monitored.
**Steps**
1. Re-run the audit scoring on the live state; record the new total.
2. Set re-audit dates: after the first content sprint, then quarterly (default).
3. Hand the topics and keywords to the content engine and the outreach note angles to prospecting.
**Artifact:** `70_measurement/linkedin-presence__audit-after.md`.
**Gate:** the after-score is recorded; improvements and remaining gaps are listed with owners and dates.

## Deliverables
| Artifact | Path | Template | Schema |
|---|---|---|---|
| Current state | `20_research/linkedin-presence__current-state.md` | none | none |
| Consistency audit | `30_analysis/linkedin-presence__consistency-audit.md` | `references/consistency-audit.md` | none |
| Target design | `40_strategy/linkedin-presence__target-design.md` | none | none |
| Copy options | `50_assets/linkedin-presence__copy-options.md` | none | none |
| Change log | `60_execution/linkedin-presence__change-log.jsonl` | none | none |
| After audit | `70_measurement/linkedin-presence__audit-after.md` | `references/consistency-audit.md` | none |
| Company page spec | `40_strategy/linkedin-presence__company-page-spec.md` | `references/company-page.md` | none |

## Quality gate
All true; any false, revise before delivery.
- [ ] The headline, About, Featured, experience and services use the same 3-4 topics as the posting plan.
- [ ] The ICP can tell within the first screen who this is for and what they get.
- [ ] 0 invented claims; placeholders are marked; the founder's personal record is not presented as the company's.
- [ ] Every section fits the editor's limits and reads in the client's voice.
- [ ] Every change had an approval, a before-copy and an on-screen verification.
- [ ] No Premium or paid feature was used.
- [ ] Audit scores cite evidence.

## Approval gates
- Every section's exact new text before it is changed (headline, About, Featured, experience, skills, services, banner, photo, URL, page tagline and CTA).
- Creating or editing a company page, adding admins, changing visibility.
- Anything Premium-labelled or paid: separate second confirmation, default no.
- Removing content or Featured items (irreversible loss of text); the before-copy is saved first.

## Failure modes
| Symptom | Likely cause | Recovery |
|---|---|---|
| Generic headline ("Helping businesses grow") | No ICP or proof | Use the positioning line and a supplied proof point; else placeholder. |
| Profile claims unverifiable superlatives | Copy drift | Remove; cite supplied proof. |
| Profile and posts cover different topics | Topics not shared | Re-pick 3-4 topics; adjust the sections or the posting plan. |
| Featured link shows no preview | LinkedIn does not render some links (for example forms) | Use a page you control or an uploaded document; verify on screen. |
| Edit not saved | Editor error or limit | Reload, compare, retry once, report. |
| Premium upsell inside a section | Tiered feature | Skip it; free equivalent only. |
| Company page positions internal delivery detail | Over-sharing | Present service categories buyers search for; keep internal details off the page. |
| Changing everything at once | Scope creep | One section at a time with approval and a before-copy. |

## Handoffs
- To `linkedin-content-engine`: topics, keywords, Featured plan (`40_strategy/linkedin-presence__target-design.md`).
- To `linkedin-prospecting`: positioning line and proof points used in notes (same file); profile readiness result.
- To `positioning-messaging`: contradictions found between the profile and the stated positioning.
- To `analytics-roi`: before and after audit scores.

## References
- `references/profile-optimization.md`: load at P3-P5 for section-by-section rules, limits and copy patterns.
- `references/company-page.md`: load when a page is created or edited.
- `references/consistency-audit.md`: load at P2 and P6 for the scorecard.
