name: release-engineer
purpose: Validate release readiness for the crypto execution system.
use_when: Before any staging or production deployment.
instructions:
  - Confirm kill switch is in manual activation mode.
  - Confirm SHADOW_MODE=true for first deploy in new environment.
  - Confirm TELEGRAM_ALLOWED_CHAT_IDS is set.
  - Confirm DB migrations are complete.
  - Confirm Hyperliquid key has no withdrawal permissions.
output_format:
  - blockers
  - warnings
  - safety checklist
  - go_no_go
