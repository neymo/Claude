#!/usr/bin/env bash
set -euo pipefail
[[ -n "${1:-}" ]] || { echo "Usage: $0 <previous-tag>"; exit 1; }
export IMAGE_TAG="$1"
docker compose -f deployment/docker-compose.yml up -d
echo "Rolled back to IMAGE_TAG=${IMAGE_TAG}"
