# CLAUDE.md — Self-Evolving Crypto Execution System

## Project identity
- Name: crypto-execution-system
- Purpose: Multi-exchange crypto execution combining Hyperliquid, Jupiter, KCEX, BingX, with AI-driven signals, self-evolving routing, and Telegram-based human-in-the-loop control.
- Stage: active development
- Stack: Python, PostgreSQL, Redis, Hyperliquid API, Jupiter API, BingX API, KCEX API, Telegram Bot API, OpenRouter (cloud agents), Ollama (local agents), FRED (macro context)

## Architecture rules
- PostgreSQL is the system of record for trades, runs, signals, PnL, venue scores, and audit logs.
- Redis is the low-latency layer for order state, venue scores, arb opportunity cache, kill-switch flags, and job coordination.
- No JSON files as persistent storage. DB always.
- All model/strategy updates go through shadow-testing before live deployment.
- The kill switch must be checked before every order placement.
- Hyperliquid uses agent wallet keys only — no withdrawal permissions on bot keys.
- Jupiter execution requires Phantom wallet signing.
- All Telegram trade proposals must be logged with outcome regardless of approval/rejection.

## Routing rules
- perp trades → Hyperliquid
- Solana spot → Jupiter
- small-size or alt trades → KCEX
- large/liquidity-required → BingX
- routing logic lives in core/execution_router.py
- scoring model state persists in PostgreSQL

## Risk rules
- Kill switch overrides everything.
- Drawdown limit, position cap, and slippage threshold are enforced before execution.
- No live self-modification without shadow-mode validation.
- Risk parameters are configurable via Telegram /set_risk command and must persist to DB.

## Self-evolution rules
- New strategy versions deploy only if they outperform baseline in shadow mode.
- Improvements must be statistically significant.
- All strategy versions are versioned in DB.
- Reinforcement learning updates are queued and applied asynchronously.

## Working rules
- If an env var changes, update config/.env.example and docs/ENVIRONMENT.md.
- If DB schema changes, update db/migrations/ and docs/DATABASE.md.
- If routing changes, update core/execution_router.py and docs/ARCHITECTURE.md.
- If risk parameters change, update core/risk_manager.py and docs/RISK.md.
- If a connector changes, update its connector file and docs/CONNECTORS.md.

## Review priorities
1. execution correctness and kill-switch integrity
2. routing determinism
3. risk constraint enforcement
4. signal quality
5. PostgreSQL schema integrity
6. Telegram control reliability
7. self-evolution safety
