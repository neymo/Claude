# System Architecture

## Overview
This system is a multi-exchange crypto execution engine with AI-driven signals, self-evolving routing, and human-in-the-loop control via Telegram.

## Component map
- `ai/signal_engine.py` — LSTM/XGBoost signal generation
- `ai/reinforcement_model.py` — RL routing optimizer
- `core/execution_router.py` — venue selection and routing
- `core/risk_manager.py` — kill switch, drawdown, position cap
- `core/market_state.py` — unified real-time market state
- `connectors/hyperliquid.py` — perp execution, WebSocket
- `connectors/jupiter.py` — Solana spot via DEX aggregator
- `connectors/kcex.py` — alt liquidity CEX
- `connectors/bingx.py` — backup derivatives CEX
- `wallets/phantom.py` — Solana wallet signing
- `wallets/proton.py` — fund routing and storage
- `telegram/bot.py` — Telegram interface
- `telegram/handlers.py` — command and signal handlers

## Execution flow
1. Signal engine generates trade proposals.
2. Execution router scores venues.
3. Risk manager validates proposal.
4. Telegram sends proposal to human (manual/hybrid) or executes directly (auto).
5. On approval: connector executes, wallet signs if needed.
6. Trade log is written to PostgreSQL.
7. Redis kill-switch is checked at every gate.
8. Feedback loop evaluates slippage/latency/PnL.
9. RL model updates routing weights in shadow mode.

## Routing logic
- perp → Hyperliquid
- Solana spot → Jupiter → Phantom signing
- small size → KCEX
- large size or high liquidity → BingX

## Venue scoring
score = liquidity_weight - slippage_cost - latency_penalty + execution_success_rate

## Arbitrage detection
Monitor bid/ask across Hyperliquid, KCEX, BingX, Jupiter.
Condition: (sell_price - buy_price) / buy_price > fee_threshold

## Self-evolution
- New strategy versions shadow-tested first.
- Live update only after statistical validation.
- All versions persisted in PostgreSQL.

## Kill switch
Redis key `killswitch:global` checked before every order. Activates on:
- drawdown exceeding threshold
- abnormal latency
- model instability

## Performance tracking
- Win rate
- Average slippage
- Latency per exchange
- PnL per venue
- Sharpe ratio
- Execution success rate
