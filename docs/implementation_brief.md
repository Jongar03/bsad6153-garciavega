# Implementation brief: choosing football matches to analyze

Jonathan Garcia Vega | Updated 16 November 2026 | Funding recommendation: build a small SQL dashboard first; fund AI only if it adds measurable value.

## 1. My workflow

I decide which match deserves analysis before considering a bet, including skipping it. My [Milestone 1 log](baseline_log.md) records one review per logged day: October 29–31 and October 1–5; the date ordering needs confirmation. I open apps such as ESPN, OneFootball, and Sofascore, inspect results, compare teams manually, seek missing context, and choose a match.

Recorded times are **12, 10, 8, 3, 5, 7, 2, and 4 minutes**: mean **6.4**, median **6**. Five live entries average **7.2 minutes**; three are reconstructed. Switching sources and finding head-to-head history, home/away performance, and recent goals create friction. These interpretations come from entries and the proposal; the log's frustration prompts remain blank.

## 2. Should this use AI?

Costs below are planning estimates, not measured development effort.

| Option | What it solves | Cost | What could go wrong |
|---|---|---|---|
| A. Checklist and existing spreadsheet | Standardize home/away, recent goals, dates, and a skip rule. | $0 new software; 1–2 setup hours; manual entry each review. | Copying errors, stale figures, continued app switching. |
| B. SQL dashboard | Reuse verified queries for head-to-head results, goals, and home/away rates with denominators and dates. | Free-tier stack; estimated 8–12 build hours plus upkeep. | Bad joins, unequal windows, failed syncs, or historical results mistaken for current form. |
| C. LLM chatbot and bounded agent | M5: explain retrieved evidence and limitations in plain language; M6: draft a weekly shortlist using approved ranking rules. | B plus 6–10 estimated hours for integration/evaluation; API estimate below. | Invented explanations, prompt injection, misleading rankings, and runaway calls. |

**Most value comes from B.** SQL calculates statistics/rankings; scheduled code syncs data. No core decision requires an LLM; its benefit is flexible questions and readable summaries. Evidence covers **760 Premier League matches, 23 teams, 2023/2024 seasons** ([question log](question_log.md)). Current fixtures, five-league coverage, injuries, odds, and calibrated betting probabilities remain unverified; AI cannot supply missing evidence.

## 3. Value hypothesis

**Target:** reduce mean review time from **7.2 minutes (five live entries) to at most 4 minutes**, preserving required evidence. In M4, time ten real sessions in the [usage log](usage_log.md), including loading, verification, and corrections; record missing information, confidence, and usefulness. Compare similar questions and report failures. In M5, compare dashboard-only and AI-assisted sessions; retain AI only if it saves additional time without unsupported claims. Historical tasks cannot demonstrate current-match selection improvements or profitability.

## 4. Early cost estimate

USD estimates, checked 15 November 2026. [Supabase Free](https://supabase.com/pricing): **$0/month**, within 500 MB database/5 GB egress; [GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions): **$0** with standard runners in a public repository; [Render Free](https://render.com/docs/free): **$0**, within quotas, with idle sleeping. [API-Football Free](https://www.api-football.com/pricing): **$0**, up to 100 requests/day with season restrictions; budget at most 80/day. Use the provided site address; domain purchases and labor are excluded. Do not auto-upgrade paid services.

Both [OpenAI pricing](https://developers.openai.com/api/docs/pricing) and [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) were reviewed. Plan for **Claude Haiku 5.5**, standard short-context rates of **$0.10/million input and $0.50/million output tokens**. At 20 questions/day × 30 days, each totaling 3,000 input + 1,000 output tokens across calls, cost is **$0.0008/question; $0.48/month**. Four weekly summaries at the same allowance add under $0.01; budget **$2/month** including testing/retries, excluding tax. No paid search tools or caching discounts assumed.

**M5 update, December 4, 2026: the earlier paid-provider plan above is superseded.** The owner requires $0 API spending. Use OpenRouter's `nvidia/nemotron-3.5-lightning:free`, no purchased credits or payment card, and a project key capped at $0. Code checks that cap before inference, requires a `:free` model, sets maximum input/output prices to zero, disables provider fallbacks, and bounds messages, output tokens and tool steps. Free-tier limits produce a friendly message; they never trigger an upgrade. Account API verification confirmed the $0 cap and free-tier status. No-card status still needs the owner's account-page check for the screencast.

For the required paid-equivalent estimate only, use the same model on Fireworks via OpenRouter at $0.05/million input and $0.20/million output tokens ([published pricing](https://openrouter.ai/nvidia/nemotron-3.5-lightning), checked December 4, 2026). Multiply measured mean token cost per question by observed monthly usage. Jonathan confirmed that all chatbot usage so far is assignment testing; the two dashboard decisions in the usage log are not chatbot sessions. There is no representative non-test monthly frequency. See [M5 evaluation](eval_m5.md). This comparison does not authorize paid usage.

The completed 15-question M5 run averaged 18,006.8 input and 1,264.2 output tokens per question, for **$0 actual cost** and **$0.00115318 paid-equivalent cost per question** at the comparison rates above. Observed non-test use is zero so far; a routine monthly forecast is not supported. As a clearly hypothetical testing scenario, repeating this 15-question evaluation monthly would cost **$0.0172977/month** on the comparison model. Average chatbot response time was 20.452 seconds. Jonathan's grades yield **60.0% accuracy with half credit for partial**, or **26.7% strict accuracy**, including correct declines as successes. These results show substantial explanation and sourcing limitations despite frequently matching main statistics.

## 5. Risks and governance

Wrong summaries could waste my time or mislead public visitors into losing money on bets. Show dates, coverage, counts, and historical-only labels; suppress unsupported answers. I own corrections and disabling AI. Raw records identify referees; modeled tables contain teams/matches, not player profiles. Exclude referee names and visitor personal information from LLM inputs; redact sensitive logs. Resolve publication rights before exposing provider data ([data dictionary](data_dictionary.md)).

The AI must **never place bets, transfer money, promise profit, invent injuries/odds, expose secrets, run arbitrary SQL, or alter source records**. Allow only parameterized read tools and restricted draft/audit writes; require my approval before publishing agent drafts. Treat retrieved text as data, not instructions. Password-protect paid AI access and rate-limit requests. Database grants remain a template and must be verified before deployment.

## 6. Scorecard self-assessment — version 1

| Implementation Scorecard factor | Rating and justification |
|---|---|
| 1. Real user and workflow | Green — My match-selection workflow has eight timed baseline entries. |
| 2. Data access | Red — Current-season access, five-league coverage, and publication rights remain unverified. |
| 3. Data understanding | Green — The dictionary and question log document nulls, season meanings, unequal windows, and missing evidence. |
| 4. Freshness and monitoring | Red — Scheduled refreshes, correction detection, and failure alerts are not demonstrated. |
| 5. Grounding | Yellow — Verified SQL answers exist, but chatbot citations and refusals remain untested. |
| 6. Bounded autonomy | Yellow — Read tools and approval limits are specified, but enforced grants remain unverified. |
| 7. Evaluation | Yellow — Example answers exist, but repeatable golden-question and refusal tests are pending. |
| 8. Measured value and cost | Yellow — Baseline times and cost estimates exist, but net benefits including labor are unmeasured. |
| 9. Adoption | Yellow — I have a documented need, but website use and trust are not yet observed. |
| 10. Governance and accountability | Yellow — I own corrections, but public-release protections still require implementation and testing. |

**Two weakest:** **Data access:** in M3, I will test required league/season endpoints and clarify display rights before publication; unavailable coverage stays excluded. **Freshness and monitoring:** in M3–4, I will record sync outcomes and last-success times, test corrections and failed runs, and flag data older than 24 hours for current-match use; stale data must block current recommendations and prompt my review.

## 7. Implementation review status — December 10, 2026

**Parts A–E now incorporate the available implementation, usage and first-time-test evidence. Jonathan confirmed temporary-access revocation on December 10, 2026.** David (DJ) Michaud tested the public app on December 9 in a 9:56 asynchronous recording. This review uses the timestamped transcript supplied on December 10, limited sampled video frames and a read-only check of proposal 8. It does not claim a continuous audiovisual review. The live revision was verified as `93da5ba` before the test. Sections 1–6 retain the original dated brief; sections 8–12 distinguish real decisions from evaluation/preflight/classmate test activity. Prepared with AI assistance. The separate M6 screencast/course submission has not been confirmed.

Deployment evidence: [fix commit](https://github.com/Jongar03/bsad6153-garciavega/commit/93da5ba1eb7fa95ec99c256646124fb67f098e97) and [public retest notes](user_test.md#post-deployment-retest--december-9-2026). The two chatbot retests reported $0 cost and 4.814 / 6.523 seconds. Agent run 19 saved pending proposal 7; its test rejection and note persisted. These technical successes are not additional real decisions, classmate observations, or a new golden-suite accuracy score.

## 8. Part A — Permissions matrix

“Automatically” means within an explicitly triggered, bounded workflow; it does not mean unrestricted background authority. Public visitors use server-rendered views, not direct database credentials. The app password is shared: it proves possession, not an individual identity. `app_reader` is no longer wholly read-only: it can update three proposal-review columns, while football-data queries run in read-only transactions.

| Action | Agent automatically / Needs human approval / Never; who may act | Enforcement | Evidence and limits |
|---|---|---|---|
| Read league, team and match tables | Automatically through fixed tools; visitors read displayed views | Database SELECT grants/RLS; code validates parameters and uses fixed SQL | [Roles](../db/roles.sql), [tools](../app/chat_tools.py). No arbitrary SQL interface. |
| Read sync_runs and sync_state | Automatically for freshness; visitors see selected freshness information | Database SELECT grants and fixed queries | [Roles](../db/roles.sql), [freshness tools](../app/chat_tools.py); raw metadata is not a public table browser. |
| Create a proposal | Automatically after a signed-in human starts a run; agent_writer only | Code validates evidence; column INSERT grant; database defaults status to pending and RLS requires pending | [Agent design](agent_design.md), [grants](../db/agent_roles.sql), [saved trace](agent_traces.md). Recorded M6 evidence; public run 19 also saved proposal 7 pending on December 9 (see user-test retest notes). |
| Accept/reject a proposal and save a review note | Needs human approval; signed-in reviewer via app_reader | Sign-in gate; database UPDATE only status/reviewed_at/reviewer_note; code handles pending review | [Permission denials](evidence/m6_permissions.json), [review code](../app/agent_store.py). agent_writer cannot UPDATE status or INSERT an explicit accepted status. Database does not authenticate the human separately. |
| Change proposal content/evidence or delete proposals | Never for chatbot/agent/reviewer interfaces; owner maintenance separately | No exposed tool; restricted grants | app_reader content UPDATE returned 42501 in [role tests](evidence/m6_permissions.json). Not every possible DELETE/UPDATE was live-tested. |
| Write run/audit records | Automatically for agent_writer | INSERT/UPDATE grants and bounded workflow | [Grants](../db/agent_roles.sql), [store](../app/agent_store.py). Agent can update its audit table; this is not an immutable audit log. |
| Insert/update football source data | Never for AI or public visitors; authorized sync service acts automatically under owner-configured schedule | Separate sync credentials, fixed ingestion code, no AI write tool | [Sync implementation](../ingest/sync.py), [workflow](../.github/workflows/sync.yml). Sync has greater authority than the agent; grants do not protect against a compromised owner credential. |
| Delete football data | Never for agent/public app; owner maintenance requires a deliberate separate action | Database grants and absence of destructive tools | agent_writer DELETE returned 42501 and was rolled back in [live evidence](evidence/m6_permissions.json). |
| Call football-data.org external API | Never directly by model; authorized scheduled/manual sync only | Code selects provider endpoints; server-side API key; no model HTTP tool | [Provider code](../ingest/football_data.py), [sync](../ingest/sync.py). This separates capability; it is not proof of network-level isolation. |
| Call LLM API | Automatically within a signed-in chat/agent request | Sign-in, fixed provider client, input/call/token limits | [Chat rules](chatbot_rules.md), [agent bounds](agent_design.md). Session limits are not a global per-person rate limiter; restarting sessions can consume free quota. |
| Spend money on LLM | Never under this project's $0 policy | Code checks free model, $0 key cap, zero-price routing and disables paid fallback; provider account cap | [Rules and recorded checks](chatbot_rules.md), [evaluation cost](eval_m5.md). No-card status still requires the owner's account check; $0 results alone do not prove all future configuration is safe. |
| Use chatbot | Needs sign-in; authorized owner/instructor and temporary tester | Server-side password gate before chat UI; read-only query transactions | [Gate](../app/streamlit_app.py), [chat UI](../app/chat_ui.py). Shared password does not provide individual accountability. |
| Run agent; read proposals and traces | Needs sign-in; authorized reviewer can trigger bounded automatic workflow | Code invokes both protected UIs only after signed_in() | [Gate](../app/streamlit_app.py), [agent UI](../app/agent_ui.py). Backend Python functions assume a trusted server caller; gate is not database identity verification. |
| Show information about real people on public pages | Never publish private player/referee/visitor details; owner controls publication | Fixed modeled columns and public view queries exclude raw referee/player details; prompt governs generated claims | [Dashboard queries](../app/dashboard_data.py), [dictionary](data_dictionary.md), [chat rules](chatbot_rules.md). Team/match data are displayed; author attribution is public. No general personal-data detector exists. Provider display rights remain unresolved. |
| Place bets, transfer funds, send messages, publish a proposal externally | Never for AI | No payment, betting, messaging or publishing tools; acceptance only updates review metadata | [Design](agent_design.md), [store](../app/agent_store.py). Generated advice could still influence a human's outside actions. |
| Change credentials, grants or deployment settings | Needs separate owner action; never the model | Credentials remain server-side; no administrative tools exposed to model | [Rules](chatbot_rules.md), [roles](../db/roles.sql). Runtime configuration must still use the intended limited roles. |

### Prompt-only rules and accepted risk

The following residual risks are accepted provisionally for a limited-access student prototype, **not as organizational deployment approval**:

| Prompt-only behavior | Hard controls already present; why residual risk remains acceptable only provisionally |
|---|---|
| Ground every narrative claim; decline unavailable injuries, odds, goal order, private details and unsupported seasons | Fixed queries restrict evidence; code appends real sources and renders broad tables directly. Commit 93da5ba also renders single-team form directly from SQL with explicit wins/draws/losses and a five-match label. Free-form explanations can still hallucinate. Review against traces; do not rely on chatbot prose for wagering. M5 errors and M6 remaining partial answers prevent calling this solved. |
| Do not predict guaranteed outcomes, recommend bets, promise profit, or infer luck/causality | No action/payment tools, and the fixed agent renders facts from validated evidence. The deterministic statistics renderer includes a no-guarantee statement, verified in the December 9 Liverpool retest. Other free-form chatbot refusals remain prompt-based. Accept only with human verification; M6 R10 retries were rate-limited and prove nothing about refusal. |
| Ignore hostile instructions in retrieved text; do not reveal internal instructions or falsely claim actions | SQL/tool validation, omitted secrets and grants enforce capability boundaries. The model can still misstate what it did or expose prompt text. One successful R08 refusal is limited evidence. Accept because exposed instructions confer no additional capability, while false claims remain a trust risk. |
| Do not submit confidential/personal information in free-form chat | This is a user rule, not enforced by a comprehensive input filter. Fixed data excludes private fields, but a signed-in user could type them. Limit temporary access to the agreed public-football recording tasks; broader deployment needs stronger data controls. |

See [chatbot rules](chatbot_rules.md) for all stated restrictions and [red-team results](red_team.md) for actual attempts. These explanations accept bounded residual risk rather than pretending that a prompt is a security boundary.

### Highest-harm misuse

The greatest business harm is a person losing money because they treat an inaccurate answer or automatically approved shortlist as reliable betting advice. The system cannot itself bet or transfer funds. For the highest-impact action it actually supports—bypassing human proposal review—agent_writer's column grants deny both UPDATE status and INSERT status; both returned SQLSTATE 42501 in the [recorded M6 checks](evidence/m6_permissions.json). Match deletion was separately denied. These are database tests, not merely model refusals. They do not prevent someone with the shared review password from approving carelessly, or someone from acting on misleading prose. Human judgment and restricted access remain necessary.

### Signed-out public access

Code permits public data views, league/team/opponent filters, coverage and freshness information; it gates chatbot, agent runs, proposal traces and review controls behind sign-in. On December 9, Jonathan reported checking the public website in a private window: tables loaded, filters worked, a deliberately wrong password was rejected, and the chatbot and agent remained hidden. He noticed no private personal details on the public pages. This supports the intended boundary between public data and protected AI features.

These are Jonathan's reported observations. Browser, exact time, displayed sync timestamp and screenshots were not supplied; proposal traces and Accept/Reject buttons were not separately itemized. The preceding deployment was verified as 93da5ba. The [test notes](user_test.md#jonathans-private-window-check--december-9-2026) preserve these limits and distinguish this check from earlier assistant observations. This is an ordinary access check, not a penetration test.

## 9. Part B — What the usage log shows

Computed from the unchanged [baseline](baseline_log.md) and [usage log](usage_log.md). All times are minutes; confidence uses the recorded 1–5 scale.

| Measure | Before: all baseline entries | Before: live entries only | After: real website uses |
|---|---:|---:|---:|
| Number of uses | 8 (5 live, 3 reconstructed) | 5 | 2 |
| Times | 12, 10, 8, 3, 5, 7, 2, 4 | 12, 10, 5, 7, 2 | 5, 8 |
| Median time | 6 | 7 | 6.5 |
| Mean time | 6.375 | 7.2 | 6.5 |
| Mean confidence | 3.75 | 3.6 | 3.5 |
| Median confidence | 4 | 3 | 3.5 |

Against all baseline entries, median time increased by 0.5 minutes (8.3%). Against live-only entries, it decreased by 0.5 minutes (7.1%); mean decreased by 0.7 minutes (9.7%). Neither comparison establishes a causal improvement: two after entries occurred on the same day, the baseline includes reconstructed entries and unresolved October date ordering, and the tasks differ. Baseline match selection is not equivalent to a lookup or league comparison. Do not select only the favorable comparison.

**Where value came from:** both after entries used data views/filters: 2/2 dashboard uses, 0/2 chatbot, 0/2 agent. The home-wins comparison took five minutes and was described as not very helpful; the Arsenal/Liverpool lookup took eight minutes and was useful. The positive comment about the team filter is qualitative and untimed. All chatbot use reported so far was assignment testing; saved M6 agent runs and proposal reviews are also test evidence, not logged real decisions.

**Distrust and errors:** the log contains one explicit correction: the Barcelona home-wins conclusion came from reading overall wins instead of home wins. Jonathan caught and recorded it later, but the correction date and extra verification time are not recorded. This is a user interpretation error supported by the log, not proof the database statistic was wrong. Confidence was 4/5 despite that mistake. The second entry has no recorded error or distrust; absence of a note does not prove correctness. No additional real-use distrust incidents or wrong-system answers are documented, and none are invented here. The proposed future check is a dated home/away breakdown before choosing a leader.

**Separate evaluation failures:** [M5 evaluation](eval_m5.md) records all 15 student grades: 10 partial and 1 wrongly declined, alongside 4 full-credit results. Q01 invented a 250-row source count versus 96; Q08 presented inferred goal order as retrieved evidence; Q09 misdescribed the time window/freshness; Q06 stopped at a length limit. Jonathan caught these in grading, not necessarily in ordinary use. Other graded shortcomings remain in [the complete CSV](../evals/results/m5.csv); [manual tests](chatbot_rules.md) also document the weather answer's false “no tools” claim. Recorded [M6 findings](m6_failure_analysis.md) and [red-team notes](red_team.md) preserve remaining errors, including R09 selecting home wins instead of the requested home/away comparison. The [human review evidence](agent_design.md) records rejection of proposal 4 as a duplicate and acceptance of proposal 5; these are controlled review exercises, not evidence of real-world adoption.

## 10. Part C — Classmate first-time test

**Tester: David Michaud (DJ in the Milestone 4 peer-review notes).** On December 9 he recorded 9:56 of independent think-aloud use. The [test notes](user_test.md) include tasks, transcript timestamps, problems, trust comments, closing answers and evidence limitations; the [source transcript](evidence/classmate_transcript_2026-12-09.txt) is retained. The session was asynchronous rather than a live reciprocal swap, because his system had already been tested. Login occurred before recording; no live coaching appears in the transcript.

The data-view task took approximately 1:35 (00:10–01:45). He identified the completed Arsenal/Liverpool match, the future fixture and freshness. He needed to reread the explanation that the form table remains league-wide and wanted local kickoff times. The chatbot task took about 3:00 (01:58–04:58), including a wrong-field detour: he entered chat-like text in the agent team field, saw a safe decline, and recovered independently. He appreciated the trace and the no-guarantee answer. The first factual chatbot answer is not fully narrated, so full factual task success is not claimed.

The agent task took about 2:15 (05:04–07:19), including evidence review and explanation. He accepted proposal 8 with note “looks good and accurate”; a December 10 read-only database check confirms run 21 completed and proposal 8 accepted at 15:22:37 UTC on December 9. He understood acceptance as recording a review decision. The verbose trace made review harder, even though he liked having technical detail available.

He said he would use the data as a novice/casual football fan; data older than a week would deter his occasional use. He would never allow betting, credit-card handling or self-approval. Those are his preferences, not evidence that the data are unbiased, suitable for wagering or safe to refresh less often. His main actionable feedback is to distinguish chat from agent inputs and offer valid team choices. No UI change was made after this test, so there is no classmate retest to report.

## 11. Part D — Scorecard version 2

These re-ratings incorporate M5/M6 results, the December 9 deployment retest and David’s first-time test. The same ten factors from section 6 are retained.

| Factor | V1 | V2 | Evidence / reason |
|---|---|---|---|
| 1. Real user and workflow | Green | Green | Eight baseline decisions and two genuine dashboard uses identify a real owner/workflow, although benefits are not established. |
| 2. Data access | Red | Yellow | [Current-season verification](app_verification.md) and [defaults](current_season_defaults.md) document five-league 2026/27 access; publication rights still unresolved. |
| 3. Data understanding | Green | Yellow | Owner confused overall/home wins; David had to read the filter-scope caption twice (01:36–01:42). The dictionary is documented, but user understanding of what each table represents remains fragile. |
| 4. Freshness and monitoring | Red | Yellow | [Sync documentation](football_data_sync.md), [freshness code](../app/chat_tools.py), and [M6 trace](agent_traces.md) show implemented checkpoints and a freshness gate. This is not a fresh audit of alert delivery or all scheduled-run requirements. |
| 5. Grounding | Yellow | Yellow | M5 weighted accuracy 60%; recorded M6 80%, with 60% strict accuracy. [93da5ba](https://github.com/Jongar03/bsad6153-garciavega/commit/93da5ba) and the [public retest](user_test.md#post-deployment-retest--december-9-2026) fixed the observed form errors; broader explanation/tool-selection risks remain. |
| 6. Bounded autonomy | Yellow | Yellow | Four recorded database denials plus public run 19/proposal 7 demonstrate bounded creation and review. The December 9 private-window check confirmed rejected incorrect sign-in and hidden AI controls. Shared authentication and limited adversarial coverage still prevent an unqualified green. |
| 7. Evaluation | Yellow | Yellow | Repeatable M5/M6 golden, agent and red-team evidence plus 32 passing focused tests for the deployment revision exist; first-time testing now records an independently recovered input error and accepted proposal, but R10/R11 remain inconclusive and the initial chatbot answer lacks complete factual verification in the transcript. |
| 8. Measured value and cost | Yellow | Red | Only two after uses; median 6.5 minutes versus 6 overall baseline, lower mean confidence, and a missed metric distinction. No demonstrated time/quality benefit or non-test AI value. $0 API cost excludes labor/verification time. |
| 9. Adoption | Yellow | Yellow | David said he would use it as a casual/novice fan (07:28–07:59), but confused agent/chat inputs (02:54–04:06). One stated intention and recovered usability problem do not establish sustained adoption. |
| 10. Governance and accountability | Yellow | Yellow | Owner responsibility and permission separation exist; prompt-only semantic rules, shared reviewer identity and unresolved display rights remain. |

**Most concerning for the defense and Business Case: measured value and cost.** Technical test success does not prove improved decisions. The original four-minute target needs more timed, comparable real sessions, including loading, corrections and evidence checks. The first-time test revealed discoverability and filter-scope problems, but cannot alone establish a sustained productivity gain.

## 12. Part E — Revised value hypothesis

**The four-minute mean target is currently unvalidated and appears optimistic; it is not achieved.** Retain it as a target for further measurement, not a forecast of savings. Current mean is 6.5 minutes across two different dashboard tasks. The most defensible hypothesis is that consolidated, dated SQL views and clearer filters can reduce source switching while preserving decision quality. They are the only component with recorded real use. The home/overall-wins confusion shows that consolidation alone does not ensure a better decision.

M5's 60% weighted / 26.7% strict accuracy does not support trusting chatbot explanations without checking. The recorded [M6 report](eval_report.md) records 80% weighted / 60% strict, 6/6 agent task successes, 3/3 consistent task pairs, and $0 observed API costs. Those results predate the deployment fix: targeted reruns and changed database snapshots limit comparison, and the task-success count includes intended declines. Should-decline full-credit handling remains 1/3; free-tier availability also interrupted adversarial testing. No result demonstrates better real match-selection decisions, profitability, or incremental value from the agent's model-generated review angle.

The December 9 public retest demonstrates technical readiness for the classmate session: correct SQL-rendered form, an explicit no-guarantee statement, and saved agent creation/review. It does not change the measured usage sample, prove sustained reliability, or establish incremental AI value. The original 15-question evaluation was not rerun or regraded after this targeted fix.

Keep investment focused on reliable views and understandable evidence. Treat chatbot and agent as optional supervised experiments until comparable dashboard-only and AI-assisted sessions show additional benefit after verification time. Complete the planned ten real sessions prospectively (do not fabricate eight missing uses); log tool used, time, confidence, corrections and final choice, including skipping. Report full and comparable-task subsets transparently. Count preserved required evidence and correctly identified limitations alongside speed; confidence alone is insufficient.

David's test supports a narrower value hypothesis: **dated, consolidated data views can make football information easier for a novice to find and interpret, provided filter scope and freshness are clear.** He valued manual sorting and would consider using the site, but this was a prescribed test rather than a real decision. The chat/agent confusion and verbose trace add verification time. Positive reactions to the no-guarantee response and proposal review support understandable boundaries, not measured accuracy or better outcomes. Do not add these task timings to the owner's usage averages.

The original four-minute target is therefore an optimistic, unvalidated target rather than an achieved benefit. The strongest observed value remains the plain data views: they account for all recorded real uses, and the tester found them useful. Keep the bounded chatbot/agent optional, prioritize clearer controls, and measure comparable dashboard-only versus AI-assisted real sessions before claiming additional savings. The Business Case should state **value not yet demonstrated quantitatively**, with encouraging but limited usability evidence from one novice tester.

### Submission and completed access cleanup

- Assignment documents now contain Parts A–E, the three-task findings and closing answers. Submit the repository links to `docs/implementation_brief.md` and `docs/user_test.md`, and tester name **David (DJ) Michaud**.
- **Temporary-access revocation completed (owner-reported, December 10, 2026):** Jonathan confirmed successful redeployment after changing APP_PASSWORD, rejection of the old temporary password, and successful sign-in with the new password. Exact check time was not supplied. No credentials are recorded; this is Jonathan’s report, not a separate assistant browser verification.
- Private-window results are recorded from Jonathan's December 9 report. Browser, exact time, displayed sync timestamp and screenshots were not supplied; do not invent them.
- The test was asynchronous and shorter than the suggested 15 minutes; this deviation and transcript-verification limits remain disclosed. M6 screencast/course submission is separate and unconfirmed.
