# Deployment Guide

## Services
- app (main execution)
- postgres
- redis
- ollama (optional local models)
- telegram_bot (runs inside app or as separate worker)

## Deploy flow
1. Build and tag image
2. Run DB migrations
3. Verify env vars
4. Deploy Compose stack
5. Check health endpoint
6. Verify DB and Redis connectivity
7. Verify Telegram bot responds to /start
8. Verify kill switch is off
9. Run smoke test in shadow mode

## Rollback
1. Re-deploy previous image
2. Kill switch stays on until verified
3. Validate DB and Redis state
4. Resume trading only after health confirmation

## Production notes
- Hyperliquid keys must be agent wallet keys only
- SHADOW_MODE=true for first deploy in new environment
- TELEGRAM_ALLOWED_CHAT_IDS must be set before any auto execution
