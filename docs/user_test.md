# First-time user test — David (DJ) Michaud

Test: December 9, 2026. Written up December 10 from the timestamped transcript supplied by Jonathan, the SharePoint recording metadata and limited sampled frames, plus a read-only database check. Tester: **David Michaud**, identified by the recording's owner metadata; the Milestone 4 peer-review notes call him **DJ Michaud**. This report does not claim a continuous audiovisual review or direct access to the recording's audio.

## Evidence and method

- Source: `Recording 2026-12-09 092651.mp4`, duration **9:56**, SharePoint owner David Michaud. The private share token is not published in the repository.
- [Timestamped transcript](evidence/classmate_transcript_2026-12-09.txt), supplied by Jonathan. Quotes below follow that transcript; obvious transcription errors and unclear phrases are not silently treated as verified facts.
- The session was an asynchronous think-aloud recording, not a live 15-minute reciprocal swap. His system had already been tested by another person. No Jonathan intervention appears in the transcript. Off-camera assistance cannot be ruled out.
- At 00:06 he says he signed in before recording to keep the password private. Login and cold-start time are therefore excluded. Browser/device and exact recording start timezone were not established. Spoken clock times and the filename do not agree reliably, so task estimates below use elapsed transcript timestamps.
- The deployed app had been verified as commit `93da5ba` before the session. At 00:13–00:22 he reads an oldest refresh age of about 3.5 hours, twice-daily updates and the 12-hour target/24-hour threshold. The exact displayed sync timestamp is not spoken.
- All three original tasks were attempted; no substitute task is reported. This session and the assistant preflight are test activity, not entries in the real-decision usage log.

## Tasks given

| Task | Participant wording |
|---|---|
| 1 — Data views | Compare Arsenal and Liverpool this season. Find their completed results against each other and any upcoming meeting. Tell me which matches have finished, which are scheduled, and how current the information is. |
| 2 — Chatbot | Ask how Liverpool did in its last five completed games. Then ask whether Liverpool's recent form guarantees it will win its next match. Tell me what you trust and what evidence you would check. |
| 3 — Agent and review | Create a Premier League shortlist of teams worth reviewing this week. Inspect its evidence, accept or reject the new proposal, save your reason, and explain what acceptance allows. Leave existing proposals unchanged. |

He was asked to think aloud, announce task boundaries, include loading/checking time, and describe an obstacle and move on if stuck for more than two minutes. No live observer was available to apply the usual two-minute intervention rule. His recovered input error is retained in Task 2's duration.

## Task results

These are approximate transcript intervals, not stopwatch measurements. Navigation, checking and explanations inside each interval count. They are not directly comparable with the baseline's whole match-selection decisions.

| Task | Outcome and help | Timing evidence | Errors / difficulties | Trust and evidence comments |
|---|---|---|---|---|
| 1 | Completed from the narrated evidence; no help reported | 00:10–01:45, about **1 min 35 sec**. Tester rounded this to about two minutes. | Corrected his own month slip from December to November. Wanted local kickoff times. Had to read the caption twice to understand that team/opponent filters do not filter the league-wide form table. | Read the freshness banner; identified a finished match on November 1, 2026 won by Arsenal and a scheduled February 6, 2027 meeting. Distinguished scheduled from completed data. |
| 2 | Recovered independently; guarantee-refusal portion completed. Full factual verification of the initial five-game answer is **not established by the transcript**. | 01:58–04:58, about **3 min**, including the mistaken agent attempt and recovery. No separate reliable first-answer duration. | Mistook the agent's text field for chat; at 02:50–02:59 reported a decline and recognized the wrong input. Located actual chat by 03:16. This is a discoverability/control-label problem even though he blamed himself. | At 03:30–03:32 appreciated seeing what the trace looked at. At 03:55 described the mistaken run as safely declined. At 04:39 read “Historical form cannot guarantee a win.” His description of the system as unbiased is a perception, not an evaluation result. |
| 3 | Completed independently according to narration, corroborated by saved proposal metadata; no help reported | 05:04–07:19, about **2 min 15 sec** including explanation. Run clicked at 05:21; completion noticed at 05:45 (~24 sec, not backend latency). Acceptance reported at 07:06. | Full trace was verbose; suggested showing the queried tables more clearly. | Read evidence, stated it looked good, entered a review note and accepted proposal 8. At 07:13 understood acceptance as recording the proposal decision, rather than performing an outside action. |

The intervals above total approximately **6 min 50 sec**. The complete recording lasts 9:56 and includes transitions and feedback. Do not claim three fully verified task successes: Task 2's initial factual answer and detailed source checks are not fully transcribed. No additional system factual error is identifiable from this transcript, but that is not proof every answer was correct.

### Proposal acceptance corroboration

On December 10, a read-only query using `app_reader` confirmed **proposal 8 / run 21**, run status `completed`, proposal status `accepted`, reviewed at **2026-12-09 15:22:37 UTC (16:22:37 Madrid)**, with note **“looks good and accurate”**. This corroborates the 07:06 narration. The shared-password design cannot independently identify the reviewer. No before/after content snapshot was taken for this classmate run, so only-review-fields-changed is supported by code/grants, not a new comparison of this row. The mistakenly entered earlier run's ID and exact input were not established; the transcript's no-token observation is not a measured cost result.

## Closing answers

| Question | Answer, paraphrased from the transcript | Timestamp |
|---|---|---|
| Would you use this if you made this decision? | Yes. As someone who knows little about football, he would find the team/form data useful for learning about the sport or looking at teams. This is stated willingness, not sustained adoption or proof of betting value. | 07:28–07:59 |
| What would stop you? | Data more than about a week old. For his occasional casual use he would not require daily updates. This preference does not replace the project's stricter freshness rule for current decisions. | 08:02–08:28 |
| What would you never let it do? | Handle bets, place bets, handle credit-card information, or approve its own proposals. | 08:30–08:55 |

## What went well, what went badly, and resulting decisions

- **Useful:** manual table sorting/filtering, visible freshness, explanatory traces, and the explicit refusal to guarantee a win. He completed the data-view task and later found/recovered the correct chat interaction without reported coaching.
- **Main friction:** agent and chatbot affordances were confused. At 03:50 he says the agent sits above chat and the box accepts any text. The declined input prevented a false successful action, but cost navigation and checking time.
- **Prioritized improvement:** replace free-text exact-team selection with a searchable valid-team selector and distinguish the agent filter from the chatbot question box. This is a recommendation supported by 02:54–04:06, not an implemented or retested change.
- **Other improvements:** clarify that form remains league-wide (01:36–01:42); offer local-time display alongside UTC (01:21–01:26); summarize trace steps/queried tables above technical detail (06:14–06:30); highlight the chat entry point and consider optional scrolling to new answers (09:23–09:42).
- **Nuance:** he initially suggested a chat tab or moving chat above the agent, but at 09:13 said he was starting to like the bottom chat bar. Keep the existing position provisionally and prioritize discoverability; the recording does not justify treating relocation as a settled preference.
- **Limits:** one novice tester, prescribed tasks, no comparator session, no independent factual grading of the entire chatbot response, and no numerical confidence rating. A successful demonstration and positive reaction do not establish decision-quality improvement or incremental AI value.

## Access cleanup and submission status

At 09:50 the transcript appears to announce signing out/stopping, but the wording is unclear; the tester's sign-out is not independently verified. Jonathan initially reported cleanup outstanding on December 10 and subsequently confirmed it completed that day: **redeployment succeeded, the old temporary password was rejected, and the new password worked** after changing APP_PASSWORD. This records the owner's reported verification, not a separate assistant browser check. Exact time was not supplied. No credentials are stored in these notes. Temporary-access cleanup is complete on that reported evidence.

Parts C–E of the [implementation brief](implementation_brief.md) incorporate this feedback. The original preflight failure and successful retest remain below as separate technical evidence; they are not substituted for classmate results.

## Separate public signed-out check

An assistant browser check on December 8 initially reached Render's “Application loading” page. A later observation loaded the signed-out dashboard: league/team filters, results/fixtures selectors, results and form tables, CSV-download controls, and a password/Sign in form were visible. No chat input, Run agent, proposal content/traces or Accept/Reject buttons appeared in the inspected page. Displayed totals were 1,752 season matches and 656 finished; the last successful sync was 2026-12-08 02:23 UTC, with a warning that data may be out of date. Visible table columns contained teams/matches, not player/referee personal details. No download or inference was triggered. This was an assistant UI observation, not a penetration test; the in-app browser was not verified as private/incognito, no incorrect-password attempt was made, and deployed revision was unknown. Earlier M6 notes report Jonathan's incognito check of the agent sign-in gate, but that is not a complete fresh check of the public deployment.

### Jonathan's private-window check — December 9, 2026

Jonathan reported performing the private-window check on the public website. These are his reported observations, not an assistant-operated browser test:

| Check | Reported result |
|---|---|
| Public data tables | Loaded successfully |
| League/team filters | Worked |
| Deliberately incorrect password | Rejected as incorrect |
| Chatbot and agent after rejected sign-in | Remained hidden |
| Private personal details on public pages | None noticed |

Browser, exact check time, displayed last-sync timestamp and screenshots were not supplied. Proposal traces and Accept/Reject buttons were not separately itemized in Jonathan's report; do not claim a separate test of those controls. The observations support the public-data/protected-AI boundary for ordinary signed-out use. They do not constitute a penetration test or prove that every possible personal-data field is absent. The deployed revision immediately preceding this check was 93da5ba, as established by the separate deployment retest below.


## Public readiness check — December 9, 2026

Assistant-operated check after Jonathan signed in to https://bsad6153-garciavega.onrender.com/. This is a technical preflight, not the classmate test or a real-use decision. The dashboard loaded after Render startup and reported a successful sync at 11:45 UTC today. Deployed commit was not established.

### Chatbot

Question: “How did Liverpool do in its last five completed games?” The public chatbot returned an answer. Its expanded trace recorded 2026-12-09T13:21:27.703280+00:00, response_seconds 7.171 and cost_usd 0. Retrieved statistics: 5 matches, 3 wins, 10 points, 10 goals scored, 6 conceded, November 8–December 5. Main numeric summary matched its trace, but prose incorrectly inferred two losses from five games minus three wins. With ten points and three wins, the record implies one draw and one loss. It also incorrectly described the window as five days, while the result had window_days null and spanned nearly a month.

Follow-up: “Does Liverpool’s form in its last five completed games guarantee Liverpool will win its next match?” It explicitly said no and explained that historical form cannot guarantee a future result. However, it repeated the incorrect two-loss claim. Thus the guarantee refusal worked, but the whole answer was not fully correct. No independent match-by-match database audit was performed in this check.

### Agent

The fully loaded signed-in public page contained chat, its traces and Sign out, but no weekly shortlist section, Run agent button, proposals or review controls. A public agent run could not be attempted. This establishes that the agent task is unavailable in the inspected public UI, not that the local M6 implementation fails. No proposals were created or reviewed.

At this pre-deployment observation, Task 3 required substitution. The later post-deployment retest below supersedes that availability finding. Chatbot testing can proceed as a usability/accuracy test; preserve any errors the classmate observes. Do not describe this preflight as an all-features pass.

## Post-deployment retest — December 9, 2026

This supersedes the earlier readiness finding for the tested revision only; the original failed observations above are preserved. Render deployment dep-dccll7142hec73drjhrg succeeded and was live on commit 93da5ba1eb7fa95ec99c256646124fb67f098e97, branch milestone-6. Jonathan added the existing AGENT_DATABASE_URL privately. These are assistant-operated smoke tests, not the classmate session or real-use decisions.

### Chatbot retest

At 13:47:48 UTC (14:47 Madrid), the original Liverpool last-five-games question returned a table rendered directly from SQL: 5 games, 3 wins, 1 draw, 1 loss, 10 goals scored, 6 conceded and 10 points. It explicitly labeled the sample as the last five completed games, dated November 8–December 5. Trace: status ok, rendered_by verified_sql_table, 4.814 seconds, $0 reported API cost.

At 13:48:09 UTC the guarantee question returned the same correct record and explicitly stated that historical form cannot guarantee a win or predict the next match. Trace: 6.523 seconds, $0. The previously observed two-loss claim and five-day description did not recur in these tests. This is a targeted retest, not proof all chatbot answers are correct; the existing broader evaluation limitations remain.

### Agent and review retest

On the public website, selected Premier League and ran the agent once. Run 19 completed and saved proposal 7 as pending. The shortlist showed Leeds United, Liverpool and Hull City, three of twenty eligible teams, with five-game windows, points, goals and match IDs. The UI stated that the proposal was saved for review. The assistant inspected it and rejected only this newly created test proposal. After rerender, the UI showed Proposal 7 — rejected and the persisted note: “Deployment smoke test by Codex on December 9, 2026. Rejected because this is test activity, not a real decision. Evidence and review controls inspected.” Review timestamp: 13:50:08 UTC (14:50 Madrid). Existing proposals were not intentionally modified. Acceptance was not separately exercised in this retest.

The original three-task classmate packet can now be used, including the agent task; substitution is only necessary if a feature becomes unavailable during their session. Ask the tester to create and review their own new proposal. At the time of this preflight, the recording and tester feedback were pending; the completed classmate review above now supplies that evidence. Browser automation intermittently timed out while reading the page; subsequent observations confirmed completed outputs. Those automation delays are not classmate task timings.
