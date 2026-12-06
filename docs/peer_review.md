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

Jonathan posted three comments on DJ's PR #6 on 30 November 2026. This summary
was prepared with AI assistance from his actual posted comments and reported
website experience; it does not claim he independently ran the offline tests.

| Posted comment | Verdict and reason | Origin |
| --- | --- | --- |
| [Missing/zero prices and route sorting](https://github.com/dmich-dev/bsad6153-michaud/pull/6#issuecomment-7266245092) | Valid: missing and zero prices are distinct; a sorting clarification would help visitors avoid interpreting alphabetical order as a numeric price ranking. This records the assessment Jonathan adopted in his posted comment. | AI-assisted code review and offline tests; posted by Jonathan. |
| [Freshness verification](https://github.com/dmich-dev/bsad6153-michaud/pull/6#issuecomment-7266255325) | Valid positive verification: UTC and elapsed age make the warning understandable, and the synthetic tests cover missing, future and stale timestamps. This does not verify the live database. | AI-assisted tests; posted by Jonathan with that limitation stated. |
| [Provider terminology](https://github.com/dmich-dev/bsad6153-michaud/pull/6#issuecomment-7266335627) | Usability issue: after selecting tencent/hy4-flash, Jonathan could not confidently compare providers because the terminology was unfamiliar. He requested definitions or tooltips. | Jonathan reported the confusion himself during his website visit. AI then explained the terms and helped phrase the comment; it was not identified in the AI's initial technical review. |

The independent observation concerns understanding the interface, not a claim
that the displayed model data is incorrect. DJ's response to these three
comments remains to be recorded after it arrives.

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

## AI-assisted review of DJ's PR #6 — 30 November 2026

Reviewed revision `6a6234db344a5b426878f972f99aab618d07865b` of
https://github.com/dmich-dev/bsad6153-michaud/pull/6 . Saved a read-only review
copy under outputs/dj_review. The assistant did not modify or post to DJ's
repository; Jonathan subsequently posted the three comments linked above.
All 12 tests in qa/m4_offline.py passed locally with synthetic data and patched
connections. These checks do not establish DJ's live database permissions,
current public deployment behavior, or independent SQL/UI number agreement.

| AI observation | Evidence | Student verdict |
| --- | --- | --- |
| Missing and zero route prices are distinct | app/streamlit_app.py:26–30 returns Not listed only for None; synthetic route tests preserve zero as 0 and tiny positive decimals exactly. | Valid — adopted in Jonathan's posted price comment; tests performed by AI. |
| Freshness handles missing, future and over-24-hour timestamps | app/streamlit_app.py:72–87 and synthetic boundary-crossing test; age is recalculated on render even with a cached timestamp. This is not an automatic refresh while a tab sits idle. | Valid — adopted in Jonathan's posted freshness comment; synthetic verification only. |
| Route price columns are strings, so header sorting is alphabetical | app/streamlit_app.py:65–69 uses rate(); shortlist caption at 44–45 warns about text sorting but route caption at 54–55 does not. Suggest the same warning on the route table; this is a usability improvement, not loss of price precision. | Valid usability improvement — Jonathan requested clarification in his price comment. |
| PR description is behind the current verification document | Description says public HTTPS deployment is still open and nine tests passed; current docs/app_verification.md:65–67 records a Railway public check and current offline suite has 12 tests. Request updated description; public deployment not independently verified here. | Not adopted in the three posted comments; no student verdict recorded. |

The posted comments and adopted assessments are recorded above. The independent
terminology observation came from Jonathan's website experience, not from these
AI findings. No independent execution of the assistant's tests is claimed.
