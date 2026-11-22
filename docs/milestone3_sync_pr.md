# Milestone 3: sync football data and schedule updates

The previous loader skipped existing records, so corrected source data never
reached the database. This change upserts new/changed fixtures, preserves
timestamps on unchanged rows, stores transactional checkpoints and sync history,
and adds a twice-daily GitHub Actions workflow with a manual trigger.

The read-only app_reader role can read data/history through RLS policies. Secrets
are read from local .env or Actions secrets, never embedded in SQL or workflow
files. The status script reports refresh freshness and seven-day write totals.

## Validation

- Student verified app_reader login, INSERT/DELETE permission denial, and Data
  API disabled in Supabase.
- Assistant ran 11 offline tests plus disposable PostgreSQL tests for upserts,
  timestamps, rollback, persistent failure logging, and status constraints.
- Live preview and first committed manual sync fetched 760 fixtures with zero
  inserts and updates, matching the prediction. app_reader read the saved run.
- GitHub manual workflow succeeded; the student-supplied 2026-11-22 query result
  confirms 10 scheduled successes spanning 4 days 17:52:04.3831.
  Evidence and links are in docs/sync_tests.md and docs/milestone3_sync_setup.md.

## AI review log

### Direct

The student requested guided implementation of assignment Parts A-D, confirmed
each Supabase setup step, and predicted zero inserts/updates before the preview.

### Read

The student reviewed and ran the role setup and safe write-denial examples with
the assistant. The student subsequently reviewed the workflow secret references,
conditional upserts, logged_sync, request_plan, execute_questions, and
compare_results, and explained rollback and correction rechecks in their own
words. This is not a claim that every changed line has been reviewed; final
review sign-off remains the student's responsibility.

### Verify

Student-run checks: scripts/check_db.py --app reported app_reader; safe INSERT
and DELETE tests returned permission denied. Assistant-run checks and actual
sync results are recorded in docs/sync_tests.md. GitHub manual execution and
the required scheduled-success span have now been verified from supplied evidence.

### Decide

The attempted CREATE POLICY encountered an existing policy. Inspection showed
all three policies already existed, so they were retained. The API lacks a
documented changed-since fixture filter; implementation uses date overlap plus
weekly full reconciliation. The student explained that existing matches must
be rechecked because the API may correct them, and chose to retain historical
data while disclosing missing leagues/current matches instead of making
unsupported comparisons.

## Before submission

- [ ] Student reviewed every change and completed the AI review log in their own words.
- [ ] Secret checks complete, including Git history.
- [x] Actions secrets configured; workflow on main; GitHub manual run succeeded.
- [x] PR 2: https://github.com/Jongar03/bsad6153-garciavega/pull/8; scheduled-run evidence in docs/sync_tests.md.
- [ ] Screencast uploaded and accessible; final PR review completed.

This local description records current evidence; editing it does not edit the
GitHub PR description automatically.
