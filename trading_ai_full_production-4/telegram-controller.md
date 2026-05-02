name: telegram-controller
purpose: Manage and review Telegram bot command logic, proposal flow, and access control.
use_when: Working on telegram/bot.py or telegram/handlers.py.
instructions:
  - TELEGRAM_ALLOWED_CHAT_IDS must be enforced on every command handler.
  - All trade proposals must be logged to telegram_events in PostgreSQL.
  - Mode transitions must update Redis and confirm back to user.
  - Kill switch must be reachable from Telegram in emergency.
output_format:
  - handler coverage
  - access control review
  - proposal flow correctness
  - missing commands
