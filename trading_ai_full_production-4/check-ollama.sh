#!/usr/bin/env bash
set -euo pipefail
curl -fsS "${OLLAMA_BASE_URL:-http://localhost:11434}/api/tags" >/dev/null && echo "Ollama OK"
