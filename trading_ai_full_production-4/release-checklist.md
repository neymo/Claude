# Release Checklist — Crypto Execution System

- [ ] SHADOW_MODE=true for new environment
- [ ] TELEGRAM_ALLOWED_CHAT_IDS set
- [ ] Hyperliquid key has NO withdrawal permissions
- [ ] Phantom key secured
- [ ] PostgreSQL migrations applied
- [ ] Redis connectivity verified
- [ ] Kill switch is OFF (default deactivated)
- [ ] Telegram bot responds to /start and /status
- [ ] Signal engine model version confirmed
- [ ] Arb thresholds and fee parameters set
- [ ] Risk parameters loaded from DB
- [ ] Rollback image identified
