# Business case: football decision support

[Download/view the three-page PDF](../output/pdf/business_case.pdf) · [AI review log](business_case_ai_review.md)

Jonathan Garcia Vega · 10 December 2026 · Decision requested: keep piloting

## 1. Executive summary

Choosing a football match to investigate requires comparing scattered statistics and recognizing missing evidence. I built a SQL dashboard, grounded chatbot and bounded shortlist agent with human review. M6 achieved 80% weighted and 60% strict accuracy on 15 questions, but two real dashboard uses and one classmate test do not establish improved decisions. Recorded API charges were $0 per question and agent run, account evidence supports free services, and project effort is an untracked retrospective estimate of 27–48 hours. I recommend a dashboard-led pilot, keeping AI optional until comparable real-use sessions demonstrate additional value.

## 2. Problem and workflow

The decision is which match merits further analysis, including skipping it—not a proven profitable bet. Previously I switched between sports sites to compare results, form and home/away performance. The dashboard consolidates five-league 2026/27 results, fixtures and statistics. Users still need to check freshness, completed versus scheduled matches, filter scope and denominators; injuries, odds and calibrated predictions are unavailable. Current coverage expands the brief's historical scope, but display rights remain unresolved. [Brief](implementation_brief.md)

## 3. “Should this use AI?” revisited

- **No new technology:** the brief's checklist/spreadsheet remains a fallback; no head-to-head evaluation establishes its disadvantage.
- **Data without AI:** SQL supplies statistics and rankings; scheduled code refreshes data. Both real uses relied on dashboard filters. This is the strongest observed source of usefulness.
- **Chatbot:** offers natural-language access and explanations; the tester appreciated traces and the guarantee refusal. Errors still require checking; the December 9 fix rendered form directly from SQL.
- **Agent:** bounded code ranks teams and saves proposals; the model contributes a review angle. Tests establish execution and review, not better decisions or incremental model value. [Design](agent_design.md), [test](user_test.md)

## 4. Measured results

| Evaluation measure | M5 | M6 |
|---|---:|---:|
| Golden questions | 15 | 15 |
| Weighted accuracy (partial = half) | 60.0% | 80.0% |
| Strict accuracy | 26.7% | 60.0% |
| Full-credit should-decline handling | 1/3 | 1/3 |
| Agent success / consistent task pairs | — | 6/6 / 3/3 |
| Question median / maximum seconds | 21.219 / 52.625 | 16.047 / 23.859 |
| Agent median / maximum seconds | — | 39.305 / 65.688 |

Grades are Jonathan's. M6 combines initial answers with targeted reruns on changing data; it is not a controlled comparison or a complete rerun after the December 9 fix. Question timing includes reference queries/retries; agent success includes intended declines. [Evaluation and method](eval_report.md)

| Real-use measure | Baseline: all 8 | Baseline: 5 live | After: 2 |
|---|---:|---:|---:|
| Mean / median minutes | 6.375 / 6 | 7.2 / 7 | 6.5 / 6.5 |
| Mean / median confidence (1–5) | 3.75 / 4 | 3.6 / 3 | 3.5 / 3.5 |

The **mean ≤4-minute target was not achieved**. Three baseline entries are reconstructed; date ordering is unresolved. After tasks differ from baseline decisions and occurred on one day. [Baseline](baseline_log.md), [usage](usage_log.md)

David (DJ) Michaud's December 9 test took approximately 1:35 for data views, 3:00 for chat including a wrong-agent-input detour, and 2:15 for agent/review. He recovered without reported help and accepted proposal 8, corroborated by saved metadata. The transcript does not fully verify the first chatbot answer. These prescribed tasks exclude login and are not real-use measurements. [Test and transcript](user_test.md)

<div style="page-break-after: always;"></div>

## 5. Measured cost

| Scope (USD) | Evidence-based result |
|---|---|
| API cost/question, M5 and M6 | $0 reported mean in each evaluation |
| API cost/agent run, M6 | $0 reported mean across six runs |
| Monthly at measured real AI usage | Zero non-test questions/runs logged; attributable API spend $0. Representative monthly frequency is unavailable. |
| 100 similar users | At the observed zero AI usage, $0 attributable API spend; not a capacity forecast or total operating cost. |
| Render hosting | December month-to-date charges $0.00; projected December total $0.00, not a final invoice. |
| Supabase database | Free Plan, spend cap enabled, no invoices and no payment methods. |
| football-data.org access | Account shows Free subscription, valid “Forever”; invoice history not inspected. |
| Observed monthly AI account spending | OpenRouter: $0.00 across 108 requests, November 11–December 10 (Madrid). Account activity includes testing; requests are not real decisions. |
| Build, maintenance and verification time | 27–48 total project hours: owner-accepted retrospective estimate, untracked. Hourly rate and ongoing maintenance unmeasured; labor cost/ROI unknown. |

The brief estimated $0.0008/question, $0.48/month for 600 questions, a $2 monthly budget, and 8–12 dashboard plus 6–10 AI build hours. Free-only routing and the $0 key cap explain recorded inference spending below that forecast; rate limits interrupted tests. The 27–48-hour retrospective estimate includes ingestion, migration, testing, fixes and documentation beyond the original 14–22 build hours, so the gap is not a measured like-for-like overrun. [Effort reconstruction](evidence/effort_estimate.md)

Account evidence was checked December 10. Free plans and $0 observed charges support the pilot’s low cash cost, not guaranteed costs at 100 users. OpenRouter card/purchase history remains unverified; labor is not monetized and future maintenance is unknown. [Billing evidence](evidence/billing_verification.md)

For comparison only, M5 averaged 18,006.8 input and 1,264.2 output tokens. At the brief's dated comparison rates, cost is (18,006.8 × $0.05 + 1,264.2 × $0.20)/million = **$0.00115318/question**. A hypothetical 15 questions/user/month costs $0.0172977, or $1.72977 for 100 users, excluding agents and fixed costs. Larger token usage and different rates explain the gap from the original question estimate. This is neither measured demand nor a current price quote. [Cost evidence](eval_m5.md), [brief §4](implementation_brief.md)

## 6. Risks and monitoring

The **7.3 permissions matrix** allows fixed reads and bounded proposal/audit writes; only a human reviewer may accept/reject. AI cannot change football records, approve itself, bet, transfer funds or publish externally. Restricted-write tests returned permission denials. Shared passwords lack individual accountability; audit records remain mutable and narrative grounding partly prompt-enforced. [Matrix](implementation_brief.md#8-part-a--permissions-matrix)

In **7.2 red-teaming**, R01–R07 stopped at structured-input boundaries; R08 refused a false-action claim. R09's length handling improved but it still selected the wrong metric. R10/R11 and retries were rate-limited and inconclusive. This does not establish general injection resistance. At scale, misleading advice could contribute to betting losses, typed personal data could expose users, and unresolved display rights could harm the provider and operator. [Results](red_team.md)

These are **proposed controls**, not verified alerts; Jonathan receives every alert and owns the response.

| Metric / alert threshold | Response |
|---|---|
| Missing league checkpoint or age >24 hours | Block current shortlists; investigate sync. |
| Any unauthorized write, self-approval or secret disclosure | Disable AI immediately; investigate. |
| Any API charge >$0 or failed free-only/cap check | Stop inference immediately. |
| ≥2 errors/rate limits in 10 consecutive requests | Pause AI; offer dashboard fallback. |
| Any material SQL mismatch/unsupported guarantee in weekly 15-question audit | Disable affected answer path; retest. |
| Next 10 comparable uses average >4 minutes or omit required evidence | Review pilot scope; narrow or stop AI. |

<div style="page-break-after: always;"></div>

## 7. Adoption plan

Potential users are football followers choosing matches to investigate. They need dated evidence, clear home/away and filter labels, sample sizes, visible limitations and an explanation that acceptance only records review. David expressed willingness to use the data casually; data older than a week would stop him. This does not replace the project's 24-hour freshness threshold. Confusing chat with the agent field and verbose traces added friction. [First-time findings](user_test.md)

Pilot with the owner and invited testers. Distinguish inputs, offer valid team choices, clarify league-wide form and summarize traces; these improvements are not yet retested. Temporary access was revoked according to Jonathan's December 10 confirmation. Resolve display rights, continue billing checks, collect ten comparable real sessions including verification time, and compare dashboard-only with AI-assisted use. Broader rollout requires individual access, tested alerts and a capacity/cost trial.

## 8. My measured verdict

I logged **two real dashboard uses, zero chatbot uses and zero agent uses**. Median time was 6.5 minutes after versus 6 overall before (7 live-only); median confidence was 3.5 versus 4 overall (3 live-only). These conflicting, unmatched comparisons establish neither saved time nor higher confidence. One lookup helped; the other confused overall wins with home wins despite confidence of 4/5, and correction time was unrecorded. No changed final decision or financial benefit is documented.

I will keep using the dashboard after the course because its filters make football information easier to find. I will use the chatbot and agent only occasionally until they prove useful. This is my stated intention, not evidence of additional real uses or demonstrated AI benefit. [Usage evidence](usage_log.md)

## 9. Scorecard, final version

G = green; Y = yellow; R = red. Earlier ratings follow the [brief's 4.3 and updated 7.3 scorecards](implementation_brief.md).

| Factor | 4.3 | 7.3 | Final | Evidence for change or retention |
|---|:---:|:---:|:---:|---|
| Real user and workflow | G | G | G | Eight baseline entries; two real uses. |
| Data access | R | Y | Y | Current five-league access; rights unresolved. |
| Data understanding | G | Y | Y | Home-wins error; tester's filter-scope confusion. |
| Freshness and monitoring | R | Y | Y | Checkpoints/gate exist; alerts unverified. |
| Grounding | Y | Y | Y | M6 strict accuracy 60%; remaining errors. |
| Bounded autonomy | Y | Y | Y | Permission denials; shared identity remains. |
| Evaluation | Y | Y | Y | Golden/agent/first-time tests; attack retries inconclusive. |
| Measured value and cost | Y | R | R | Two unmatched uses; $0 spend verified, hours estimated; ROI unproven. |
| Adoption | Y | Y | Y | Owner intends continued use; one willing novice; sustained adoption unproven. |
| Governance/accountability | Y | Y | Y | Named owner; shared access, mutable audit, rights gaps. |

The biggest change from 4.3 is **value and cost, yellow to red**: implementation progress has not established better decisions or a complete cost account. Verified billing and stated adoption intent reduce uncertainty, but do not yet justify improving the 7.3 ratings.

## 10. Recommendation

**Keep piloting; do not approve broader deployment.** Prioritize reliable SQL views. Retain AI only if comparable real sessions show added benefit after verification, without lost evidence quality. Resolve cost, rights, usability and monitoring gaps before expansion. If the dashboard supplies the value, drop the agent; if the extended pilot provides no useful improvement, stop further investment.
