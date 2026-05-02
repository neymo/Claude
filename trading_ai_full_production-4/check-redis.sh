#!/usr/bin/env bash
set -euo pipefail
redis-cli -u "${REDIS_URL:-redis://localhost:6379/0}" ping | grep -q PONG && echo "Redis OK"
