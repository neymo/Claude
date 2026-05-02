#!/usr/bin/env bash
set -euo pipefail
IMAGE_TAG="${IMAGE_TAG:-latest}"
docker compose -f deployment/docker-compose.yml up -d
echo "Deployed IMAGE_TAG=${IMAGE_TAG}"
