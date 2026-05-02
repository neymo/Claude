CREATE INDEX IF NOT EXISTS idx_trade_proposals_status ON trade_proposals(status);
CREATE INDEX IF NOT EXISTS idx_trade_proposals_venue ON trade_proposals(venue);
CREATE INDEX IF NOT EXISTS idx_trade_executions_venue ON trade_executions(venue);
CREATE INDEX IF NOT EXISTS idx_trade_executions_created_at ON trade_executions(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_venue_scores_venue_time ON venue_scores(venue, recorded_at DESC);
CREATE INDEX IF NOT EXISTS idx_arb_opportunities_pair ON arb_opportunities(pair, detected_at DESC);
CREATE INDEX IF NOT EXISTS idx_telegram_events_chat_id ON telegram_events(chat_id, created_at DESC);
