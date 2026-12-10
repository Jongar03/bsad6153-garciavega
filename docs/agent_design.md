# Milestone 6: weekly football review shortlist

**Task:** draft up to three teams worth reviewing this week using their last five completed 2026/27 games, with exact statistics and match IDs, for Jonathan to accept or reject.

**Trigger and output:** a signed-in **Run agent** button accepts a league and an optional exact team name. The output is a pending proposal, never a bet or prediction. Accept/Reject changes only the review status, timestamp and note; it does not change football records or publish anything elsewhere.

**Design choice:** use the explicitly permitted fixed workflow. The next tool is known in advance: check freshness, fetch form, select up to three teams, generate a constrained review angle, validate evidence, save. A model-directed loop adds no value here. SQL ranks by points per match, then goals, league and team ID. The model makes one call selecting an angle from a small enum for each selected team; code renders all factual text from SQL. A team requires five completed games and a latest game within 30 days. Ties at the cutoff are disclosed. Cross-league rankings are descriptive, not strength-adjusted. This narrows the M1 weekly-shortlist idea to the available data.

**Enforced limits:** at most eight recorded workflow steps, one model completion, 4,096 completion tokens (including provider reasoning), 80 characters for a team name, a 120-second work deadline, and $0 API spend. Only a free model, a verified $0 key cap, zero-price providers and no fallback are allowed. Database statements and HTTP requests have bounded timeouts. Stop/decline on stale data, insufficient samples, unsupported inputs, missing IDs or invalid model output. Final audit persistence has its own bounded database timeout.

**Data and authority:** reuse M5 freshness and form tools. Reads run through the agent_writer connection; a new save_proposal(content, evidence) operation inserts only run_id, content and evidence. Code verifies that every cited match exists and belongs to the selected team's retrieved evidence before insertion. The database supplies pending status. agent_writer can SELECT the data and agent tables, INSERT/UPDATE runs, and INSERT only the three proposal columns. app_reader can SELECT both tables and UPDATE only status/reviewed_at/reviewer_note. RLS permits the corresponding operations and no public access. Passwords stay out of version control.

**Implementation plan recorded before coding:** (1) add tables and exact role grants; (2) reuse read tools with a scoped connection context; (3) implement bounded shortlist workflow and constrained model output; (4) add signed-in review UI; (5) execute permission, trace, task, golden-question and adversarial checks; (6) document actual outcomes and student review separately.

## Permission proof

Live verification passed on December 8, 2026 using scripts/check_agent_permissions.py. Each connection verified current_user as the actual limited role. All four commands below returned SQLSTATE 42501 (insufficient_privilege), and every transaction was rolled back. No football record or proposal was changed by these checks.

| Connected role | Command | Result |
|---|---|---|
| agent_writer | DELETE FROM public.match WHERE false | 42501; rolled back |
| agent_writer | UPDATE public.agent_proposals SET status='accepted' WHERE false | 42501; rolled back |
| agent_writer | INSERT INTO public.agent_proposals(run_id,content,evidence,status) VALUES (0,'test','{}','accepted') | 42501; rolled back |
| app_reader | UPDATE public.agent_proposals SET content='tampered' WHERE false | 42501; rolled back |

## Human review evidence

Jonathan reported that the agent section required sign-in in an incognito session and exposed review controls after sign-in. Proposal 5 was accepted and Proposal 4 rejected. Database comparisons show only status, reviewed_at and reviewer_note changed; proposal content/evidence stayed fixed. Proposal 5's initial acceptance saved an empty note, so the exact student-approved note was subsequently added through app_reader with explicit authorization; only reviewer_note changed in that repair. Proposal 4's duplicate-reason note saved through the UI. See `docs/evidence/m6_review_*.json`. These observations do not constitute a full authentication security audit.
