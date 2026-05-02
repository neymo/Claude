#!/usr/bin/env bash
set -euo pipefail
curl -fsS -X POST https://api.hyperliquid.xyz/info \
  -H "Content-Type: application/json" \
  -d '{"type":"meta"}' >/dev/null && echo "Hyperliquid reachable"
