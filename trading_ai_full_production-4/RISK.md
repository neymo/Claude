# Risk Management

## Constraints
- Max position size per trade: `MAX_POSITION_SIZE_USD`
- Max drawdown: `MAX_DRAWDOWN_PCT`
- Slippage threshold: `SLIPPAGE_THRESHOLD_PCT`
- Exchange exposure caps configurable per venue

## Kill switch
- Redis key `killswitch:global`
- Set to 1 to halt all execution
- Checked in risk_manager before every order
- Triggers on:
  - drawdown exceeds threshold
  - abnormal latency detected
  - model instability flag raised

## Self-evolution safety
- No live deployment without shadow-mode validation
- Statistical significance required (p < 0.05)
- Strategy versions logged in PostgreSQL
- All RL updates are async, queued, shadow-tested

## Telegram risk controls
- /set_risk adjusts risk parameters and persists to DB
- /auto_off forces all execution to manual
- Kill switch can be activated via Telegram in emergency

## Audit
- All risk events logged to `audit_events` in PostgreSQL
