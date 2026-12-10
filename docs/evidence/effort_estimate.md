# Retrospective effort estimate - proposed, not measured

Prepared December 10, 2026 from `git log --all --no-merges` and milestone documents. This is an AI-proposed reconstruction for owner review, not a timesheet or a measured labor result. Commit dates identify work periods, not active human effort; AI-generated commits, batched work, pauses and unattended runs prevent converting timestamps into hours.

## Evidence and proposed assumptions

| Work phase | Dated evidence | Proposed active hours |
|---|---|---:|
| Football setup, ingestion, database and initial data checks | October 28-November 10: setup, ingestion, dictionary and M2 completion commits | 8-14 |
| Scheduled sync, current-season migration and dashboard | November 16-30: M3 sync/tests, five-league migration, filters, freshness fixes and M4 review | 6-10 |
| Chatbot implementation, evaluation and diagnostics | December 4 evaluation notes; December 5 chatbot commit; December 6 diagnostics | 5-9 |
| Agent, permissions, evaluations and red-team work | December 8 workflow, SQL rendering and provider compatibility/evidence commits | 5-9 |
| Final deployment fixes, first-time test review and implementation review | December 9-10 SQL-form fix, deployed agent configuration, classmate evidence and access revocation | 3-6 |
| Total proposed reconstruction | Sum of phase ranges | 27-48 |

These hour bands are judgment assumptions suggested by the documented task scope; the repository does not establish a minimum or maximum actual duration. Each phase includes its associated build, testing, fixing and documentation effort once. Do not separately add testing/fixing hours again. Exclude unattended API waits, deployment waits, sync runs and the classmate's own time. Earlier appliance-project work is excluded. Current business-case preparation and ongoing future maintenance are not estimated here.

The original brief estimated 8-12 dashboard hours plus 6-10 AI hours (14-22 combined), a narrower forward-looking scope. The proposed reconstruction covers more ingestion, evaluation, migration, fixes and documentation; scope differences and uncertain recall prevent treating the gap as a measured overrun. No hourly rate is available; no dollar labor cost is claimed. Post-course maintenance cannot be inferred from these one-off project phases.

Status: owner accepted the overall 27-48-hour range on December 10, 2026 as reasonable and authorized its use as a retrospective, untracked estimate. Phase allocations remain reconstruction assumptions, not independently recalled or measured hours. No ongoing maintenance estimate or hourly rate was supplied.
