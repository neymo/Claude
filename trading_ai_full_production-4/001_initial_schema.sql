CREATE TABLE IF NOT EXISTS trade_proposals (
  id BIGSERIAL PRIMARY KEY,
  pair TEXT NOT NULL,
  side TEXT NOT NULL,
  trade_type TEXT NOT NULL,
  chain TEXT,
  size_usd NUMERIC NOT NULL,
  entry_price NUMERIC NOT NULL,
  take_profit NUMERIC,
  stop_loss NUMERIC,
  confidence NUMERIC NOT NULL,
  venue TEXT NOT NULL,
  reason TEXT,
  status TEXT NOT NULL DEFAULT 'pending',
  model_version TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS trade_executions (
  id BIGSERIAL PRIMARY KEY,
  proposal_id BIGINT REFERENCES trade_proposals(id),
  venue TEXT NOT NULL,
  fill_price NUMERIC,
  fill_size NUMERIC,
  slippage NUMERIC,
  latency_ms NUMERIC,
  fee NUMERIC,
  pnl NUMERIC,
  fill_quality NUMERIC,
  success BOOLEAN NOT NULL DEFAULT FALSE,
  tx_hash TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS venue_scores (
  id BIGSERIAL PRIMARY KEY,
  venue TEXT NOT NULL,
  liquidity_weight NUMERIC NOT NULL DEFAULT 0,
  slippage_cost NUMERIC NOT NULL DEFAULT 0,
  latency_penalty NUMERIC NOT NULL DEFAULT 0,
  execution_success_rate NUMERIC NOT NULL DEFAULT 1,
  composite_score NUMERIC NOT NULL DEFAULT 0,
  recorded_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS signal_versions (
  id BIGSERIAL PRIMARY KEY,
  version_label TEXT NOT NULL UNIQUE,
  model_type TEXT NOT NULL,
  weights JSONB NOT NULL DEFAULT '{}'::jsonb,
  shadow_win_rate NUMERIC,
  is_live BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS risk_parameters (
  id BIGSERIAL PRIMARY KEY,
  param_name TEXT UNIQUE NOT NULL,
  param_value NUMERIC NOT NULL,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS arb_opportunities (
  id BIGSERIAL PRIMARY KEY,
  pair TEXT NOT NULL,
  buy_venue TEXT NOT NULL,
  sell_venue TEXT NOT NULL,
  buy_price NUMERIC NOT NULL,
  sell_price NUMERIC NOT NULL,
  spread_pct NUMERIC NOT NULL,
  executed BOOLEAN NOT NULL DEFAULT FALSE,
  pnl NUMERIC,
  detected_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS telegram_events (
  id BIGSERIAL PRIMARY KEY,
  chat_id BIGINT NOT NULL,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS audit_events (
  id BIGSERIAL PRIMARY KEY,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
