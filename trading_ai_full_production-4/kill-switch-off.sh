#!/usr/bin/env bash
set -euo pipefail
redis-cli -u "${REDIS_URL:-redis://localhost:6379/0}" DEL killswitch:global
echo "Kill switch DEACTIVATED"
