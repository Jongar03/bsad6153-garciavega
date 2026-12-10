# Business case AI review log

10 December 2026. AI revised the existing draft, then audited numbers and claims against saved evidence. This does not claim Jonathan's final sign-off or access to his billing pages.

## Sources and numerical audit

- `implementation_brief.md`: original options, value target, estimates, 7.3 permissions and both historical scorecards. Original dated sections were distinguished from the December 10 update.
- `baseline_log.md`, `usage_log.md`: eight baseline entries, five live; two real dashboard uses; no recorded real chatbot/agent uses. Evaluation and classmate activity were excluded.
- `../evals/results/m5.csv`: independently recounted 15 rows: three correct, one correctly declined, ten partial, one wrongly declined. Weighted (4 + 10/2)/15 = 60%; strict 4/15 = 26.7% rounded.
- `../evals/results/m6_golden.csv`: independently recounted 15 rows: eight correct, one correctly declined, six partial. Weighted (9 + 6/2)/15 = 80%; strict 9/15 = 60%.
- `../evals/results/m6.csv`: six rows marked successful; success includes intended declines. Report defines three consistent task pairs, not identical generated text.
- Independently recalculated question median/maximum times: M5 21.219/52.625 seconds; M6 16.047/23.859. Agent: 39.305/65.688. Cost columns sum to $0 in all three files. Timing definitions and targeted-rerun limitations checked in `eval_report.md`.
- `user_test.md` and `evidence/classmate_transcript_2026-12-09.txt`: approximate task intervals, wrong-field recovery, adoption answers and limitations. Proposal acceptance corroboration is reported from the existing read-only check, not a new database query in this audit.
- `red_team.md` and brief permissions matrix: distinguish structured input rejection, database denials and model behavior; rate-limited attacks remain inconclusive.
- `eval_m5.md`: measured token means and dated paid-equivalent rates; no current pricing claim.

Baseline minutes total 51: mean 6.375, median 6. Five live entries total 36: mean 7.2, median 7. After times 5 and 8: mean/median 6.5. Confidence means: 30/8 = 3.75, 18/5 = 3.6, 7/2 = 3.5; medians 4, 3 and 3.5. Target is mean ≤4 minutes, not median. Paid equivalent: (18,006.8 × 0.05 + 1,264.2 × 0.20)/1,000,000 = $0.00115318/question; ×15 = $0.0172977; ×100 = $1.72977. These projections exclude agents and fixed costs.

## Corrections made

| Draft issue or overstatement risk | Audited correction |
|---|---|
| Existing draft said classmate outcomes/feedback were unverified. | Incorporated the newly available transcript and test notes: approximate durations, recovered input confusion, acceptance and closing answers. Preserved incomplete factual verification of the initial chatbot answer. |
| Existing draft said the classmate's reason to stop was unknown. | Recorded data older than a week as his casual-use barrier; retained the project's stricter 24-hour rule. |
| Existing draft required temporary-access revocation. | Recorded Jonathan's December 10 confirmation that it was completed; did not claim independent verification. |
| Existing scorecard showed data understanding green in 7.3 and final. | Corrected 7.3 to yellow and retained yellow, matching the updated brief and observed interpretation problems. |
| Existing evaluation/adoption rows still described missing classmate findings. | Replaced with actual evidence and its limits; one willing novice is not sustained adoption. |
| Time savings or improved confidence could be inferred from the favorable subset. | Included overall and live-only baseline comparisons, unmatched tasks and small sample; no causal improvement claimed. |
| Test activity could inflate real usage or establish agent value. | Kept two dashboard uses separate from all AI/classmate tests; no changed final decision or financial benefit claimed. |
| Weighted accuracy could imply full correctness. | Reported weighted and strict results, full-credit decline rate and retained-initial-answer caveat. |
| Zero traces could imply zero total cost or verified billing. | Restricted $0 to recorded inference charges; labeled zero-use extrapolation, hypothetical paid scenario, and unknown fixed/labor costs. |
| Successful boundary tests could imply general injection resistance. | Preserved incomplete R09 and inconclusive R10/R11; separated code/database controls from prompts. |
| Proposed alerts or UI fixes could appear implemented. | Explicitly labeled monitoring proposed and usability changes not retested. |
| First-person post-course commitment could be invented. | Stated that commitment remains unrecorded; requested the owner's intention. |

Overstatement risks above describe corrections/checks during revision, not invented quotations from Jonathan.

## Remaining evidence limits

Requested actual hosting/database/data-API charges, LLM billing-page total/card status, build/maintenance hours and post-course intent. These were not available during this audit. No billing page was inspected, so the assignment's billing verification cannot be certified. Actual total operating cost and personal future intention remain explicit gaps rather than fabricated facts.

## Final formatting verification - December 10, 2026

Rendered `docs/business_case.md` to `output/pdf/business_case.pdf` with the reproducible `scripts/render_business_case.py` script. The PDF has exactly **three A4 pages**, verified with pypdf. Rendered all three pages with Poppler and visually inspected them: no clipped text, overlapping content, split tables or orphaned headings. All ten sections remain, with sections 1-4 on page 1, 5-6 on page 2 and 7-10 on page 3. Body text is 10-point Arial with 12-point leading; table text is 9-point. Page numbers and consistent headings are included. Evidence labels retain links to the repository files relative to the PDF location.

The Markdown content and evaluation grades were unchanged during formatting. Use the verified PDF for fixed three-page pagination; other Markdown viewers may paginate differently. Evidence gaps listed above remain unresolved.

## Final evidence-limited submission revision

At the owner's request, finalized the wording without inventing account charges, labor hours, additional uses or personal intentions. Replaced the request-for-confirmation wording in the measured verdict with an explicit evidence-based recommendation for post-course use, distinguished from a personal commitment. The existing two-use sample and unverified billing/fixed-cost disclosures remain. The document is complete as an evidence-limited case; billing-page verification and a confirmed personal intention are still not fulfilled assignment observations.


## New billing evidence - Render

The user supplied a Render billing screenshot on December 10. Recorded services and pipeline minutes at $0.00 each, total month-to-date unbilled charges $0.00 USD, and a separate projected December total of $0.00 USD. This supersedes the earlier lack of Render billing-page evidence only; it does not verify a full-month invoice or other providers. Evidence retained in docs/evidence/billing_verification.md. Business case/PDF consolidation will follow the remaining one-at-a-time evidence questions.


OpenRouter Activity evidence received: displayed past-month spending $0.00 across 108 account-level requests. Preserve the distinction between API requests, evaluation questions, agent runs and real decisions. Full details and date-source qualification are in docs/evidence/billing_verification.md. Payment-card and purchase-history status remain unverified.


## Owner-confirmed effort estimate

Jonathan accepted 27–48 total project hours as a reasonable retrospective estimate and explicitly required it to be labeled untracked. Updated the cost table accordingly. The range was reconstructed from milestone scope and commit dates, not calculated from elapsed commit timestamps. Phase splits are assumptions; ongoing maintenance and an hourly rate remain unmeasured. See evidence/effort_estimate.md.


## Consolidated final update — December 10, 2026

Supersedes earlier pending-evidence statements where specified:

- Incorporated verified Render December month-to-date charges of $0.00, with its $0.00 projection separately labeled; Supabase Free Plan, enabled spend cap, no invoices/payment methods; and football-data.org Free subscription valid “Forever.” These are distinct forms of evidence, not three finalized monthly invoices.
- Added OpenRouter $0.00 account spending across 108 requests for November 11–December 10 in Madrid. Exact dates derive from the supplied browser URL; the screenshot says Past 1 Month. No claim that 108 requests are questions, agent runs or real decisions. Purchase/card history remains unverified.
- Incorporated the owner-accepted 27–48-hour retrospective, untracked estimate. Compared it with the original 14–22-hour build forecast while explaining broader scope. No hourly rate, measured overrun or future maintenance estimate was invented.
- Replaced unconfirmed post-course intention with Jonathan's explicit decision to keep using dashboard filters and use AI only occasionally until useful. Recorded it separately in the usage log without adding any real-use rows.
- Retained red for measured value/cost: better cost evidence does not establish improved decisions, monetized labor, ROI or scale capacity. Updated adoption evidence without claiming sustained use.

Remaining limits are specific: only two unmatched real uses, uncertain ongoing maintenance and labor valuation, unverified scale costs and OpenRouter payment/purchase settings, and unresolved display rights/monitoring. These do not negate the newly verified billing evidence or confirmed personal intention. The body and review log distinguish measured results, retrospective estimates, projections and future intentions.

Final PDF regenerated after consolidation: pypdf confirmed exactly three pages. Poppler renders of all three updated pages were visually inspected; all ten sections and tables fit without clipping or overlaps, at unchanged 10-point body/9-point table text. The executive summary remains five sentences.


## GitHub submission packaging

Based on the completed Milestone 6 branch. Replaced local nested-checkout links with repository-relative evidence links and regenerated the identical three-page layout. Supporting billing screenshots, effort reconstruction and the reproducible PDF renderer are included. Unrelated root-workspace changes are excluded.
