# Runbook

## Health checks
- app: `curl -fsS http://localhost:8080/health`
- db: `./scripts/check-db.sh`
- redis: `./scripts/check-redis.sh`
- hyperliquid: `./scripts/check-hyperliquid.sh`
- telegram: check bot responds to /status

## Kill switch
- Activate: `redis-cli SET killswitch:global 1`
- Deactivate: `redis-cli DEL killswitch:global`
- Via Telegram: /auto_off (stops auto but not kill switch level)

## Manual trade intervention
- Use /auto_off to pause execution
- Use Telegram manual mode to approve/reject proposals individually

## Model update procedure
1. Deploy new model in shadow mode
2. Collect 100+ observations
3. Compare against baseline
4. If significant improvement: promote via `scripts/promote-model.sh`
5. Keep previous version in DB for rollback

## Restore priorities
1. Kill switch off verification
2. PostgreSQL connectivity
3. Redis connectivity
4. Telegram bot
5. Exchange connectors
6. AI signal engine
