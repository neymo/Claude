#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
status=0
check_file(){ [[ -f "$ROOT/$1" ]] && echo "[OK] $1" || { echo "[MISSING] $1"; status=1; }; }

echo "=== Validating crypto-execution-system ==="
check_file "CLAUDE.md"
check_file "main.py"
check_file "config/.env.example"
check_file "core/execution_router.py"
check_file "core/risk_manager.py"
check_file "core/market_state.py"
check_file "connectors/hyperliquid.py"
check_file "connectors/jupiter.py"
check_file "connectors/kcex.py"
check_file "connectors/bingx.py"
check_file "wallets/phantom.py"
check_file "wallets/proton.py"
check_file "ai/signal_engine.py"
check_file "ai/reinforcement_model.py"
check_file "ai/arb_engine.py"
check_file "telegram/bot.py"
check_file "telegram/handlers.py"
check_file "db/migrations/001_initial_schema.sql"
check_file "deployment/docker-compose.yml"

if grep -R "your-project\|registry.example.com" "$ROOT" >/dev/null 2>&1; then
  echo "[WARN] Placeholder values still present"
fi
exit "$status"
