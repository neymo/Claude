#!/usr/bin/env bash
set -euo pipefail
VERSION="${1:-}"
[[ -n "$VERSION" ]] || { echo "Usage: $0 <version_label>"; exit 1; }
: "${DATABASE_URL:?DATABASE_URL not set}"
psql "$DATABASE_URL" -c "UPDATE signal_versions SET is_live = FALSE WHERE is_live = TRUE;"
psql "$DATABASE_URL" -c "UPDATE signal_versions SET is_live = TRUE WHERE version_label = '$VERSION';"
echo "Model version $VERSION promoted to live"
