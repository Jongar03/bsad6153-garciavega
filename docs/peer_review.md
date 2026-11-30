# Milestone 4 peer review

## Review received from DJ Michaud — PR #11

30 November 2026. Assistant-prepared implementation record; student review pending.

DJ's AI-assisted finding: the missing-score notice sums all leagues even when
form is filtered to one league. Assistant assessment: valid, reproduced with
synthetic coverage containing one missing final score only in Premier League.
Student verdict: Pending personal review.

Resolution: app/streamlit_app.py now filters the notice coverage by the selected
league. All five leagues still aggregates all coverage. The original global
coverage remains available to the freshness check; team/opponent selection
continues to affect only the match table, not league form.

Validation: 29 offline tests passed. The new regression test checks the notice
appears for All five leagues and Premier League, disappears for La Liga, and
returns when switching back. It also confirms the all-five freshness message
remains available while La Liga is selected.

DJ also observed 134 finished La Liga matches versus 130 in older screenshots.
These captures were not simultaneous, so this is consistent with a later sync,
not proof of a calculation error. Keep original evidence dated; a fresh paired
SQL/UI capture with UTC and successful-sync timestamps remains to be collected.
DJ did not inspect Render credentials; no deployment-credential verification
is claimed from his review.

## Review of DJ's project

Pending: partner PR review, student's verdicts on AI suggestions, an independently
found issue, and links to the student's posted comments. This record does not
claim those requirements are complete.

## Draft reply to DJ (not posted)

Thanks, DJ. I fixed the missing-score notice so it follows the selected league,
while the freshness check still uses all-five-league coverage. I added a
regression test with a missing score only in Premier League: the notice appears
for Premier League and All five leagues, but not La Liga. All 29 local tests pass.
I also recorded your timestamp suggestion for the next paired SQL/UI capture;
the older 130 and newer 134 finished-match counts were captured at different
times. The PR remains open for your review.

## Visitor-facing Assistant message — 30 November 2026

DJ noted that the unconfigured Assistant asked public visitors to add
APP_PASSWORD. Assistant assessment: valid usability issue, not a password leak.
Student verdict: Pending personal review. The unconfigured message now says
"Assistant coming in Week 5." Setup instructions remain in README.md.
Two new tests verify the unconfigured message has no setup instruction or
password field, and configured sign-in still displays the password form without
exposing the protected placeholder. All 31 local tests passed.

Draft reply (not posted): Thanks, DJ. I replaced the public setup instruction
with "Assistant coming in Week 5." APP_PASSWORD setup is documented in the
README. Tests cover both configured and unconfigured sign-in; all 31 local tests
pass. This addresses the visitor-facing message, not a leaked password.
