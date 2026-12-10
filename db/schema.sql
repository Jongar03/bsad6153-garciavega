-- Football database: see docs/schema.md for the design and relationships.
-- Provider-namespaced IDs are primary keys: API-Football positive;
-- football-data.org negative source IDs. See docs/football_data_sync.md.
-- IF NOT EXISTS permits reruns but does not migrate existing tables.
BEGIN;

-- One row per provider-specific league.
CREATE TABLE IF NOT EXISTS public.league (
    league_id integer PRIMARY KEY,
    name text NOT NULL,
    country text NOT NULL,
    first_seen_at timestamptz NOT NULL DEFAULT now(),
    last_updated_at timestamptz NOT NULL DEFAULT now()
);

-- One row per provider-specific team.
CREATE TABLE IF NOT EXISTS public.team (
    team_id integer PRIMARY KEY,
    name text NOT NULL,
    first_seen_at timestamptz NOT NULL DEFAULT now(),
    last_updated_at timestamptz NOT NULL DEFAULT now()
);

-- One row per match, linked to its league and both teams.
CREATE TABLE IF NOT EXISTS public.match (
    match_id integer PRIMARY KEY,
    league_id integer NOT NULL REFERENCES public.league (league_id),
    home_team_id integer NOT NULL REFERENCES public.team (team_id),
    away_team_id integer NOT NULL REFERENCES public.team (team_id),
    season integer NOT NULL,
    match_date timestamptz NOT NULL,
    status text NOT NULL,
    home_goals integer,
    away_goals integer,
    first_seen_at timestamptz NOT NULL DEFAULT now(),
    last_updated_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT different_teams CHECK (home_team_id <> away_team_id),
    CONSTRAINT nonnegative_home_goals CHECK (home_goals >= 0),
    CONSTRAINT nonnegative_away_goals CHECK (away_goals >= 0)
);

-- Missing scores remain NULL; zero means a known score of zero goals.
-- Audit defaults apply on insertion. Milestone 3 update logic must explicitly
-- maintain last_updated_at while preserving first_seen_at.
CREATE TABLE IF NOT EXISTS public.agent_runs (
    run_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    started_at timestamptz NOT NULL DEFAULT now(),
    finished_at timestamptz,
    status text NOT NULL DEFAULT 'running'
        CHECK (status IN ('running','completed','declined','failed','limit')),
    goal text NOT NULL,
    steps jsonb NOT NULL DEFAULT '[]'::jsonb,
    tokens_in integer NOT NULL DEFAULT 0 CHECK (tokens_in >= 0),
    tokens_out integer NOT NULL DEFAULT 0 CHECK (tokens_out >= 0),
    cost_usd numeric NOT NULL DEFAULT 0 CHECK (cost_usd >= 0)
);
CREATE TABLE IF NOT EXISTS public.agent_proposals (
    proposal_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    run_id bigint NOT NULL REFERENCES public.agent_runs(run_id),
    created_at timestamptz NOT NULL DEFAULT now(),
    content text NOT NULL,
    evidence jsonb NOT NULL,
    status text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','accepted','rejected')),
    reviewed_at timestamptz,
    reviewer_note text
);
COMMIT;
