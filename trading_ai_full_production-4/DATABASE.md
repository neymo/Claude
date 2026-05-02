# Database Design

## PostgreSQL tables
- `trade_proposals` — signals, venue, confidence, status
- `trade_executions` — fill details, slippage, latency, pnl
- `venue_scores` — historical scoring per venue
- `signal_versions` — strategy/model versions
- `risk_parameters` — configurable risk settings
- `arb_opportunities` — detected and executed arbitrage
- `telegram_events` — all command and approval events
- `audit_events` — system-level audit

## Redis keys
- `killswitch:global` — bool flag
- `venue:score:<venue>` — current venue score
- `arb:latest` — latest arb opportunity cache
- `order:state:<order_id>` — transient order state
- `ratelimit:<venue>` — per-venue rate limit counter
- `session:<chat_id>` — Telegram session state

## Rules
- Redis is never the canonical record.
- Every trade execution must be logged in PostgreSQL.
- Risk parameters are read from DB at startup and after every /set_risk command.
- Strategy versions are immutable once deployed live.
