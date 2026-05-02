#!/usr/bin/env bash
set -euo pipefail
: "${DATABASE_URL:?DATABASE_URL not set}"
psql "$DATABASE_URL" -c "select 1;" >/dev/null && echo "PostgreSQL OK"
