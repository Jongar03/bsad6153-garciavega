# Milestone 4 recording guide

Target: about 5 minutes. This is a presentation outline, not a claim that the
student recorded or independently verified anything beyond the saved evidence.

## Before recording

Open https://jongar-footbal.me, the student-run SQL result or its saved screenshot,
docs/code_tour.md, and PR #11 with DJ's review and fixing commits. Close email,
.env, Render environment settings and other private windows. Enable microphone
and capture the website window. Make a ten-second practice recording and play
it back to confirm screen and voice are captured. Keep the final video 4–6 minutes.

## Required unresolved item

The rubric explicitly requires one incorrect AI code-tour claim (a cross) and
its correction. The saved checks do not yet identify such a claim. Do not invent
one or present DJ's implementation bug as a code-tour error. Ask the professor
whether a genuine peer-review correction can substitute; use that alternative
only if approved. Prepare other segments while awaiting clarification.

## Timed outline

- 0:00–0:30: Introduce the student football dashboard and show the custom domain.
  Explain that it uses stored football-data.org 2026/27 data across five leagues.
- 0:30–1:15: Show the live freshness banner. Read its actual sync time and age;
  explain the 12-hour refresh target. Do not call the data real-time.
- 1:15–2:00: Select Premier League, All season matches, Arsenal FC and Liverpool FC.
  Explain that the filter finds either home/away order, while totals and form stay
  league-wide. Describe the actual difficulty from the usage log and the change.
- 2:00–2:50: Show the website and the SQL evidence from 30 November, 16:17:30 UTC.
  The saved pairs are all-league 1752/593 and Premier League 380/120. The recorded
  sync was 08:46:09 UTC. If current totals differ, identify the dated screenshot;
  do not imply an old result verifies a newly changed total. Show the count query.
- 2:50–3:40: Show the real incorrect code-tour claim and correction, if one is found,
  or the professor-approved alternative. This segment is not ready without that.
- 3:40–4:40: Show DJ's missing-score-warning comment and app/streamlit_app.py
  lines 100–102. Explain why the old global notice was misleading under La Liga
  and how selected-league coverage fixes it. The assistant's regression test uses
  a missing Premier League score and verifies no La Liga warning. Mention the
  visitor-facing Assistant message correction if time permits.
- 4:40–5:00: Show the open PR and summarize what the website helps you do and one
  real limitation. Keep the PR open; recording does not require merging it.

## After recording

Play the whole video back, check readable text and audible narration, and verify
it lasts 4–6 minutes. Upload using your course's accepted platform and check that
the professor can open the link. Submit the PR URL, public domain, peer-review
link, and video URL. Do not mark the video complete before a real recording exists.
