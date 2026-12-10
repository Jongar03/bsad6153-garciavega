-- Also included in db/roles.sql. Run as owner after schema.sql.
-- Set agent_writer's password privately in the SQL editor, never in this file.
BEGIN;
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname='agent_writer') THEN
    CREATE ROLE agent_writer LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;
  END IF;
END $$;
GRANT USAGE ON SCHEMA public TO agent_writer;
GRANT SELECT ON public.league, public.team, public.match, public.sync_runs,
    public.sync_state, public.agent_runs, public.agent_proposals TO agent_writer;
REVOKE ALL ON public.agent_runs, public.agent_proposals FROM PUBLIC;
REVOKE ALL ON public.agent_proposals FROM agent_writer, app_reader;
GRANT SELECT ON public.agent_runs, public.agent_proposals TO app_reader, agent_writer;
GRANT INSERT, UPDATE ON public.agent_runs TO agent_writer;
GRANT INSERT (run_id, content, evidence) ON public.agent_proposals TO agent_writer;
GRANT UPDATE (status, reviewed_at, reviewer_note) ON public.agent_proposals TO app_reader;
ALTER TABLE public.agent_runs ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.agent_proposals ENABLE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS agent_runs_select ON public.agent_runs;
CREATE POLICY agent_runs_select ON public.agent_runs FOR SELECT TO agent_writer, app_reader USING (true);
DROP POLICY IF EXISTS agent_runs_insert ON public.agent_runs;
CREATE POLICY agent_runs_insert ON public.agent_runs FOR INSERT TO agent_writer WITH CHECK (true);
DROP POLICY IF EXISTS agent_runs_update ON public.agent_runs;
CREATE POLICY agent_runs_update ON public.agent_runs FOR UPDATE TO agent_writer USING (true) WITH CHECK (true);
DROP POLICY IF EXISTS agent_proposals_select ON public.agent_proposals;
CREATE POLICY agent_proposals_select ON public.agent_proposals FOR SELECT TO agent_writer, app_reader USING (true);
DROP POLICY IF EXISTS agent_proposals_insert ON public.agent_proposals;
CREATE POLICY agent_proposals_insert ON public.agent_proposals FOR INSERT TO agent_writer WITH CHECK (status='pending');
DROP POLICY IF EXISTS agent_proposals_review ON public.agent_proposals;
CREATE POLICY agent_proposals_review ON public.agent_proposals FOR UPDATE TO app_reader USING (true) WITH CHECK (true);
DROP POLICY IF EXISTS agent_writer_select ON public.league;
CREATE POLICY agent_writer_select ON public.league FOR SELECT TO agent_writer USING (true);
DROP POLICY IF EXISTS agent_writer_select ON public.team;
CREATE POLICY agent_writer_select ON public.team FOR SELECT TO agent_writer USING (true);
DROP POLICY IF EXISTS agent_writer_select ON public.match;
CREATE POLICY agent_writer_select ON public.match FOR SELECT TO agent_writer USING (true);
-- These policies also work if metadata tables have RLS enabled later.
DROP POLICY IF EXISTS agent_writer_select ON public.sync_runs;
CREATE POLICY agent_writer_select ON public.sync_runs FOR SELECT TO agent_writer USING (true);
DROP POLICY IF EXISTS agent_writer_select ON public.sync_state;
CREATE POLICY agent_writer_select ON public.sync_state FOR SELECT TO agent_writer USING (true);
COMMIT;
