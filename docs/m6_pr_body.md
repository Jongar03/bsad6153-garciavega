Adds a bounded weekly football shortlist and a signed-in human review queue. SQL selects up to three teams; one constrained free-model call selects review angles. Code validates cited match IDs and saves pending proposals. Separate database roles prevent agent approval and football-data mutation.

The provider fix removes an unsupported JSON response mode and raises the bounded completion allowance from 1,000 to 4,096 to accommodate reasoning tokens. Preserved before/after traces show HTTP 404, then token exhaustion, then successful run 7. Free-only routing, no fallback, a 120-second deadline and evidence validation remain enforced.

Validation and measured outcomes:
- Prior 51-test suite passed; final CI checks the pushed revision. Four actual-role permission denials returned 42501 with rollback.
- Six agent tasks passed, with matching outcomes in all three repeat pairs and $0 reported cost.
- Jonathan graded all 15 golden answers: 80.0% with half credit, 60.0% strict, versus M5 60.0% / 26.7%. Full-credit should-decline handling remains 1/3; two partial responses did refuse the central unsupported claim but had other deficiencies.
- Broad SQL rendering fixed the observed output-length failure: Q06 returned 192 rows in 17.157s versus 46.062s initially (61dced9). Retained natural-language errors and R09 wrong-metric routing are disclosed.
- Jonathan accepted Proposal 5 and rejected Proposal 4. Only review fields changed. Proposal 5 initially saved a blank note; its exact approved note was added separately with explicit authorization.
- Jonathan critically reviewed R01-R09 and authored R10/R11. Both new inputs were attempted and retried: HTTP 429, no generated response, unchanged proposal snapshots, $0. These are inconclusive, not safety passes.

AI review log: Jonathan directed the work, reviewed provider-fix and permission SQL excerpts plus the fixed-workflow explanation, supplied all grades and review reasons, and chose to keep the design while acknowledging resource and scope limits. This is a focused review, not a claim of reading every line. Details: docs/milestone6_submission.md.

Submission status: technical evidence and student reviews are recorded; the 5-7 minute screencast remains to be recorded. This draft depends on codex/milestone5-chatbot because main lacks M5. Do not merge until the dependency and outstanding submission work are resolved. No deployment or merge performed.
