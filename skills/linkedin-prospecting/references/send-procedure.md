# Send procedure (serialised) and account hygiene

Load at P8-P9. Never start without the P7 approval on file.

## 1. Pre-flight (once per session)
1. Read the approved list and the outreach log; build the "already done" set; skip anyone already `sent` or `verified`.
2. Confirm on screen: signed in as the intended sender; no warning banner; the Sent invitations page loads.
3. Record the pending count and the day's cap (default at most 20 a day, hard ceiling 25, about 80 a week; lower for a new or quiet account, start 10-15 and raise only with approval).
4. Confirm no other session or tool is sending from the account.

## 2. Per-person loop (one person at a time; never batch)
1. Open the person's profile by URL from the approved row.
2. Verify on screen: name, current role and organisation match the approved row. Mismatch: stop, log `exception: skipped` (reason: mismatch), ask.
3. Find the button: Connect. If the profile shows Follow, open More and look for Connect. If there is none, log `exception: skipped` (reason: no connect) and move on. If it shows Pending, log `exception: skipped` (reason: pending). If Message only and 1st degree: log `exception: disqualified` (reason: already connected) and route to follow-up.
4. Click Connect. In the dialog choose "Add a note". If the dialog offers "Send without a note", do not click it.
5. If the dialog shows a Premium label, a quota message or an upsell: Cancel; stop; report (guardrail).
6. Paste the approved text exactly. Check on screen: the recipient name in the dialog, the full text, the character counter within the limit.
7. Click Send.
8. Confirm the outcome on screen: the button now reads Pending (or the profile shows "Pending"). If an error toast appears (limit, restriction): stop everything and report.
9. Append the log line now (section 4) with status `sent` only if Pending was seen; otherwise `attempted` (add `exception: failed` and `error` if the attempt did not succeed).
10. Wait (default 60-180 seconds, varied) before the next person.
Unwanted dialogs at any point: press Cancel, Dismiss or the close icon. Never "Send without a note". Never click Premium prompts.

## 3. Stop conditions
- "Invitation limit reached", weekly limit message, restricted-account notice, CAPTCHA, authwall, unusual-activity warning, any Premium or payment prompt, a mismatch you cannot explain, or three consecutive failures.
- On stop: do not retry, do not switch accounts or networks, do not upgrade. Record the exact message and time; report.

## 4. Log line (jsonl; fields per `outreach-log.schema.json`)
Required on every line: `at, channel:"linkedin", action:"invite_sent", status, operator`. For a line with status `sent` or `verified` the schema also requires `approval_id, approved_text_hash, text_hash, hash_match, contact_basis, evidence`. Always write them:
- `approval_id`: the AP ID from the approval package (`AP-<nnn>`).
- `approved_text_hash`: the full 64-hex SHA-256 of the approved text, copied from the approval package row.
- `text_hash`: SHA-256 of the text actually pasted in the dialog (read back from the dialog, line endings normalised to `\n`).
- `hash_match`: `text_hash === approved_text_hash`. If false, do not click Send; stop and report.
- `contact_basis`: `platform_native_connection` for an invite (the person is a 2nd or 3rd degree result of a normal search and the invite goes through LinkedIn's own flow). Use `unknown` and hold if the client's exclusion rules are unclear.
- Also: `slug, name, organization, prospect_id, message_id, variant, exception` (`failed` goes with status `attempted` and `error`; `skipped` and `disqualified` keep the current status), `evidence` (what was seen on screen), `verification` (`on_screen_confirmation` when Pending was seen).
Write the line before opening the next profile.

## 5. Pacing and limits
| Item | Default | Source / status |
|---|---|---|
| Daily invites | at most 20 (default), hard ceiling 25; about 80 a week; fewer when pending backlog is high | founder rule (field notes, 2026); `platform-safety.md` section 4 |
| Pause between sends | 60-180 s, varied | default |
| Weekly cap | LinkedIn does not publish; reported about 100 for free accounts | Phantombuster, 2025-26; La Growth Machine, 2026 (third-party; re-verify before use) |
| Session length | at most 45 minutes, then rest | default |
| Profile views | human pace; no loops | default |
Weekly-limit risk rises with a large pending backlog plus another session sending. If the limit is hit: stop and wait for reset; never upgrade.

## 6. Pending-backlog hygiene
- Check Sent invitations before each campaign and weekly: count, oldest age.
- Backlog over 150 pending, or invites older than 3 weeks: propose withdrawing the stale ones ([APPROVAL]; it changes the account). Withdraw only with approval, one at a time, logged. (150 is a default, adjustable.)
- Withdraw before re-inviting; do not re-invite the same person within 3 weeks.
- Keep acceptance rate in view: a falling rate means message or targeting problems, not a reason to raise volume.

## 7. Verification (P9)
1. Open Sent invitations; for each logged `sent` row find the person; append a `verified` line (`verification.method: sent_items_page`) or, if not found, a line with `exception: failed`, `error` and `supersedes` pointing at the earlier `log_id`.
2. Reconcile counts: logged sent equals visible pending increase.
3. Write `60_execution/linkedin-prospecting__sent-verification.md` with matches, mismatches, and actions.

## 8. Failure modes
| Symptom | Cause | Recovery |
|---|---|---|
| Duplicate invite risk after a crash | Status unknown | Check Sent invitations first; never re-send blindly. |
| Wrong text sent | Paste error | Log `status: attempted`, `exception: failed`, `error: wrong text`, stop, report; withdraw only with approval. |
| Send button disabled | Over limit or note too long | Recount; shorten only with re-approval; else stop. |
| Profile shows "Connect" opens a different dialog | UI change | Cancel; stop; report. |
