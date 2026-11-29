# Algorithm and platform notes (sourced, dated, to be re-verified)

Load at P4-P5. Every claim carries a source and year. LinkedIn does not publish its ranking weights. Treat every third-party number as a directional hint, not a rule. All items are "(re-verify before use)" unless re-checked in the current engagement. Verified by web fetch on 29 Nov 2026 unless noted "field notes".

## 1. What LinkedIn itself has said (strongest evidence)
- A LinkedIn team member quoted by Buffer (Buffer, "How LinkedIn's Algorithm Works in 2026, According to the LinkedIn Team", Dec 2025) says the algorithm focuses on the value and content shared in the post, that meaningful comments from people who usually engage with the topic count as engagement, that hashtags are "a nice to have, not a need to have", that the algorithm infers interests from profile information and activity, and that the headline should reflect your expertise. The same article says links are not penalised when the post adds value. (re-verify before use)
- Implication: align the profile with the topics you post about, write for people who care about the topic, and use few hashtags.

## 2. Third-party reports (directional)
| Topic | Report (each figure: re-verify before use) | Source and year | Use |
|---|---|---|---|
| Dwell time | Treated as a ranking input; a LinkedIn 2020 engineering post is cited as confirmation; the often-quoted "61-second" figure is not traceable to LinkedIn. | Sendible, Sep 2026 | Write posts and slides worth reading to the end; do not chase a time figure. |
| Comments | "The dominant active signal"; weights vary by estimate and are unconfirmed. | Sendible, Sep 2026 | Reply to every comment, early. Comment quality over count. |
| Saves | "Strong, comparatively new signal", reportedly weighted above a like; "about 5x a like" is a commonly cited, unconfirmed figure. | Sendible, Sep 2026 | Write reference-worthy posts (checklists, local lists, frameworks). |
| First 60-90 min | "Golden hour": early engagement, especially comments, widens distribution. | Sendible, Sep 2026 (field notes, late 2025-2026) | Be present for the first hour; warm up first. |
| Document (PDF) carousels | Highest average engagement among formats: about 6.60% (Dataslayer, Feb 2026, updated Jul 2026, citing a practitioner report and its own tests); about 6.6% (Sendible, 2026); company-page benchmark about 7.0% vs 4.5% text and 3.25% link (Socialinsider, 2025, via field notes). Buffer's own data also finds PDF carousels lead. | Dataslayer 2026; Sendible 2026; Socialinsider 2025; Buffer 2025 | Use carousels for teach-and-save content; design quality matters more than the format label. |
| External links | Reach loss reported between 17% and 36% across studies (Ordinal overview, 2026: one analysis 26.5%, one 36% median gap on a 358,000-post sample, one 18.8% in Apr 2025); personal profiles show little in Ordinal's data; some sources claim 50-60% (Sendible 2026, Dataslayer 2026, unconfirmed). LinkedIn's team says links are not penalised when they add value (Buffer, Dec 2025). Links in the first comment cost many clicks (Ordinal 2026) and one source says that workaround is penalised (Dataslayer 2026, unverified). | as listed | Evidence is mixed. Default: link only when the link is the point of the post (for example an application form); put it in the body with `https://`; test your own cohort (P3). |
| Posting frequency | Buffer's analysis of over 2 million posts suggests 2-5 posts per week (Buffer, Dec 2025); Sendible gives the same range and warns that more than one a day can reduce your own reach (practical advice, unconfirmed, Sep 2026); Ordinal reported engagement holding about steady from 1 to 6 posts a week (field notes, 2026). | as listed | Default one post a day only for a time-boxed sprint where every post is different; otherwise 2-5 a week. |
| Best time | Buffer, 4.8 million posts, published Sep 2026: best day Wednesday then Thursday and Friday, Monday and Tuesday lowest; best slots Wed 4 PM, Fri 3 PM, Fri 4 PM; broad window 3-8 PM weekdays, in the poster's local time; peaks have shifted later than in 2025; "a starting point", test on your own audience. LinkedIn's own blog cites research favouring Tuesday. | Buffer 2026 | Default 3:30 PM weekdays; override with own analytics. |
| Hashtags | Do little for reach; use at most 3, inline and relevant. | Buffer Dec 2025; Dataslayer 2026 | Max 3 (default). |
| Topic consistency ("360Brew") | Reported that the system matches post text to profile headline/About and rewards narrow, consistent topics. Source claims are unverified. | Dataslayer 2026; AuthoredUp 2025-26 via field notes | Keep posts within 3-4 profile topics; align profile via `linkedin-presence`. |
| Platform trend | Median impressions per post fell about 47% between June 2024 and May 2025 in one 3M-post analysis (AuthoredUp, via field notes). | AuthoredUp 2025 | Compare an account only to its own baseline. |
| Engagement bait | Described as demoted in 2026 write-ups; LinkedIn has long discouraged it. | DEV Community, 2026 (low authority) | Never use it; it also violates the guardrails. |

## 3. Formats and mechanics (verify in the composer)
- Post text limit 3,000 characters; "see more" cuts the feed text at roughly 140 characters on mobile and 210 on desktop (observed, third-party, hublead.io, 2026; not documented by LinkedIn). Put the hook and the reason to read within about 140 characters.
- Document posts: PDF, PPT(X), DOC(X); 100 MB and 300 pages maximum (Planable, 2025, third-party; re-verify before use).
- Link handling: LinkedIn rewrites URLs to `lnkd.in`; write `https://` or a bare domain will not linkify (field notes, Nov 2026, tested). Dismiss the preview card to read as text (script `dropCard`). The Featured section may not render previews for some links, for example Google Forms (field notes).
- Scheduling: LinkedIn's native scheduler (clock icon beside Post) is free (tested 21 Nov 2026 in the field notes).

## 4. Connection invites and notes (used by `linkedin-prospecting`)
- Free-account notes: 200 characters is the working limit (hublead.io, LinkedIn Help cited as confirming 19 Sep 2026; La Growth Machine 2026; Phantombuster 2025-26). Premium is reported at 300 characters (La Growth Machine 2026, field notes). Counts of free personalised notes per month are reported inconsistently (3 per month in one source, 10 in another): treat as unknown and detect from the invite dialog (G0 check).
- Weekly invitation cap: roughly 100 per week for free accounts, not published by LinkedIn (Phantombuster, Apr 2025, modified Jul 2026; La Growth Machine 2026). Safe daily volume about 20 (Phantombuster). This repo's default is lower: at most 20 invites a day, hard ceiling 25, about 80 a week (`platform-safety.md` section 4).
- LinkedIn Help pages could not be fetched by tools in this session (robots restriction); the numbers above are third-party. (re-verify before use)

## 5. Operating rules derived
1. Write for dwell and saves first (clear structure, one idea, useful end), comments second, likes last.
2. Give a reason to forward and answer the obvious questions in the post.
3. Be present in the first hour; reply to every comment.
4. Keep the profile and posts on the same 3-4 topics.
5. Do not rely on any single study. When sources conflict, run the account's own A/B in the sprint and decide from cohorts.
6. Date-stamp this file when re-verified; remove claims that cannot be re-found.

## 6. Re-verification checklist [WEB_SEARCH]
Re-check at the start of each sprint: LinkedIn official posts on ranking; Buffer/Sendible/Hootsuite/Ordinal studies from the last 6 months; invite note limits in the invite dialog (screen, not blog); document upload limits in the composer; link penalty studies; best-time studies. Record date, source, finding, conflict.
