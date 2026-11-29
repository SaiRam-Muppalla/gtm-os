# Studying other creators' tactics (ethically)

Load when the client asks "do what <creator> does" or the diagnosis needs outside patterns. Output: structure-level patterns, never text. Output path: `20_research/linkedin-content-engine__creator-study.md`.

## 1. Rules
- Public data only: posts visible without special access, on a normal signed-in session. No scraping at scale, no fake accounts, no contacting the creator for data.
- Study structure, timing, format and topic. Never copy sentences, stories, images or slide designs. Never present another person's story as the client's.
- Pick 3-5 creators in the client's niche with an audience similar to the client's ICP. Record why each was chosen. Do not name private individuals in repo files; keep names in the engagement data room only.
- Do not use the grey-zone tactic of mislabelling announcements as LinkedIn "new position" or "work anniversary" post types to borrow their reach. Skip comment-bait, unverifiable superlatives and engagement pods entirely.

## 2. Procedure
1. [BROWSER] For each creator, open their recent posts at human pace and record up to 30 posts: format, hook text (for analysis only, keep it in the study file, not in drafts), topic, visible reactions/comments, date. Stop at any authwall or rate limit.
2. [CODE] Compute average and median reactions by post type per creator (personal milestone, how-to, opinion, partner/brand promo, carousel, poll). In one past study, personal milestone posts averaged about 301 reactions against about 52 for brand or partner promos (field notes, 2026, one creator); do not generalise.
3. Normalise: reactions depend on audience size. Compare within a creator, not across creators, unless you divide by follower count (shown publicly).
4. Extract patterns into a table: pattern | structure | observed evidence (n posts) | fits our client? | risk.
5. Reusable patterns seen in practice: open-loop hooks ending in "..."; narrow, verifiable superlative plus a deadline; "bookmark this" local lists with named organisations; contrast structures; promised serial posts; a soft pitch after valuable content.
6. For each pattern decide: adopt (structure only), adapt, or skip. Write the client's version from the client's own facts, in the client's voice.
7. Copy check [CODE]: compare each draft with the study file by 6-word shingles; any shared 6-word sequence, rewrite. Record the result.
8. Test adopted patterns in the sprint as labelled experiments; measure against the client's own baseline (P9).

## 3. Output skeleton
```markdown
# Creator study: <niche>, <date>
Creators studied (n) and selection reason | posts captured per creator
## Performance by type (per creator): type | n | mean | median
## Patterns: pattern | structure | evidence | fit | adopt/adapt/skip
## Excluded tactics and why (bait, mislabelling, pods, unverifiable claims)
## Experiments for the sprint: pattern | post slot | hypothesis | kill rule
## Copy check result
```

## 4. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Draft echoes a creator's wording | Study text was in the writer's context | Remove the study text from writer briefs; give only the abstract pattern. |
| Pattern needs a story the client lacks | Borrowed shape, no content | Ask for a true story or skip the pattern. |
| Conclusions from one viral post | Outlier | Use medians; require n of at least 5 posts per type. |
