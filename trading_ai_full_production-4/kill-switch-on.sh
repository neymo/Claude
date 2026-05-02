#!/usr/bin/env bash
set -euo pipefail
redis-cli -u "${REDIS_URL:-redis://localhost:6379/0}" SET killswitch:global 1
echo "Kill switch ACTIVATED"
