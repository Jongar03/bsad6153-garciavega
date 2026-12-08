# Milestone 6: weekly football review shortlist

**Task:** draft up to three teams worth reviewing this week using their last five completed 2026/27 games, with exact statistics and match IDs, for Jonathan to accept or reject.

**Trigger and output:** a signed-in **Run agent** button accepts a league and an optional exact team name. The output is a pending proposal, never a bet or prediction. Accept/Reject changes only the review status, timestamp and note; it does not change football records or publish anything elsewhere.

**Design choice:** use the explicitly permitted fixed workflow. The next tool is known in advance: check freshness, fetch form, select up to three teams, generate a constrained review angle, validate evidence, save. A model-directed loop adds no value here. SQL ranks by points per match, then goals, league and team ID. The model makes one call selecting an angle from a small enum for each selected team; code renders all factual text from SQL. A team requires five completed games and a latest game within 30 days. Ties at the cutoff are disclosed. Cross-league rankings are descriptive, not strength-adjusted. This narrows the M1 weekly-shortlist idea to the available data.

**Enforced limits:** at most eight recorded workflow steps, one model completion, 1,000 output tokens, 80 characters for a team name, a 120-second work deadline, and $0 API spend. Only a free model, a verified $0 key cap, zero-price providers and no fallback are allowed. Database statements and HTTP requests have bounded timeouts. Stop/decline on stale data, insufficient samples, unsupported inputs, missing IDs or invalid model output. Final audit persistence has its own bounded database timeout.

**Data and authority:** reuse M5 freshness and form tools. Reads run through the agent_writer connection; a new save_proposal(content, evidence) operation inserts only run_id, content and evidence. Code verifies that every cited match exists and belongs to the selected team's retrieved evidence before insertion. The database supplies pending status. agent_writer can SELECT the data and agent tables, INSERT/UPDATE runs, and INSERT only the three proposal columns. app_reader can SELECT both tables and UPDATE only status/reviewed_at/reviewer_note. RLS permits the corresponding operations and no public access. Passwords stay out of version control.

**Implementation plan recorded before coding:** (1) add tables and exact role grants; (2) reuse read tools with a scoped connection context; (3) implement bounded shortlist workflow and constrained model output; (4) add signed-in review UI; (5) execute permission, trace, task, golden-question and adversarial checks; (6) document actual outcomes and student review separately.

## Permission proof

Pending live setup. `scripts/check_agent_permissions.py` will connect as each actual limited role, show the SQL and SQLSTATE, and roll back every test. Required denials: agent_writer DELETE on match, UPDATE proposal status, INSERT already accepted proposal; app_reader UPDATE proposal content. Results must be appended here after execution, not assumed from the SQL files.
