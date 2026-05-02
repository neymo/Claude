
import os
os.makedirs("output", exist_ok=True)

requirements_txt = """# ── Core HTTP & async ──────────────────────────────────────────────────────────
requests==2.32.3
httpx==0.27.0
aiohttp==3.9.5
websocket-client==1.8.0
websockets==12.0

# ── AI / LLM ──────────────────────────────────────────────────────────────────
openai==1.35.3
litellm==1.40.10
anthropic==0.29.0

# ── Exchange connectors ────────────────────────────────────────────────────────
ccxt==4.3.50
eth-account==0.11.3
web3==6.19.0

# ── Database ──────────────────────────────────────────────────────────────────
psycopg2-binary==2.9.9
sqlalchemy==2.0.30
alembic==1.13.1

# ── Cache / queue ─────────────────────────────────────────────────────────────
redis==5.0.6
celery==5.4.0

# ── Telegram bot ──────────────────────────────────────────────────────────────
python-telegram-bot==21.3

# ── Config & env ──────────────────────────────────────────────────────────────
python-dotenv==1.0.1
pyyaml==6.0.1
pydantic==2.7.4
pydantic-settings==2.3.1

# ── Data & market feeds ───────────────────────────────────────────────────────
pandas==2.2.2
numpy==1.26.4
fredapi==0.5.2

# ── Logging & observability ───────────────────────────────────────────────────
structlog==24.2.0
prometheus-client==0.20.0

# ── Scheduling ────────────────────────────────────────────────────────────────
apscheduler==3.10.4

# ── Utilities ─────────────────────────────────────────────────────────────────
tenacity==8.3.0
python-dateutil==2.9.0
uuid==1.30
"""

setup_sh = """#!/usr/bin/env bash
# =============================================================================
#  trading-ai-system — setup.sh
#  Full environment bootstrap: Python venv, dependencies, DB, Redis, Ollama
# =============================================================================
set -euo pipefail

# ── Colours ───────────────────────────────────────────────────────────────────
RED='\\033[0;31m'; GREEN='\\033[0;32m'; YELLOW='\\033[1;33m'
BLUE='\\033[0;34m'; CYAN='\\033[0;36m'; NC='\\033[0m'

log()   { echo -e "${BLUE}[SETUP]${NC} $1"; }
ok()    { echo -e "${GREEN}[OK]${NC}    $1"; }
warn()  { echo -e "${YELLOW}[WARN]${NC}  $1"; }
fail()  { echo -e "${RED}[FAIL]${NC}  $1"; exit 1; }

PYTHON_MIN="3.10"
VENV_DIR=".venv"
ENV_FILE=".env"
ENV_EXAMPLE=".env.example"
REQUIREMENTS="requirements.txt"

# =============================================================================
# 1. SYSTEM CHECK
# =============================================================================
log "Checking system dependencies..."

command -v python3 >/dev/null 2>&1 || fail "python3 not found. Install Python >= ${PYTHON_MIN}"
command -v pip3    >/dev/null 2>&1 || fail "pip3 not found."
command -v git     >/dev/null 2>&1 || warn "git not found — version tracking unavailable."
command -v curl    >/dev/null 2>&1 || fail "curl not found. Required for Ollama install."
command -v docker  >/dev/null 2>&1 && ok "Docker found." || warn "Docker not found — manual DB/Redis setup required."
command -v psql    >/dev/null 2>&1 && ok "psql found."   || warn "psql not found — DB validation will be skipped."
command -v redis-cli >/dev/null 2>&1 && ok "redis-cli found." || warn "redis-cli not found."

# Python version check
PY_VER=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
log "Python version: ${PY_VER}"
python3 -c "import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)" \
  || fail "Python >= ${PYTHON_MIN} required. Found ${PY_VER}."
ok "Python version OK."

# =============================================================================
# 2. VIRTUAL ENVIRONMENT
# =============================================================================
log "Setting up virtual environment at ${VENV_DIR}..."

if [ -d "${VENV_DIR}" ]; then
  warn "Existing venv found. Re-using it. Run 'rm -rf ${VENV_DIR}' to reset."
else
  python3 -m venv "${VENV_DIR}"
  ok "Virtual environment created."
fi

# Activate
# shellcheck source=/dev/null
source "${VENV_DIR}/bin/activate"
ok "Virtual environment activated."

# Upgrade pip
pip install --upgrade pip setuptools wheel --quiet
ok "pip, setuptools, wheel upgraded."

# =============================================================================
# 3. PYTHON DEPENDENCIES
# =============================================================================
log "Installing Python dependencies from ${REQUIREMENTS}..."

[ -f "${REQUIREMENTS}" ] || fail "${REQUIREMENTS} not found in project root."

pip install -r "${REQUIREMENTS}" --quiet
ok "All Python dependencies installed."

# =============================================================================
# 4. ENVIRONMENT FILE
# =============================================================================
log "Checking environment configuration..."

if [ ! -f "${ENV_FILE}" ]; then
  if [ -f "${ENV_EXAMPLE}" ]; then
    cp "${ENV_EXAMPLE}" "${ENV_FILE}"
    warn ".env created from .env.example — fill in real values before running."
  else
    fail ".env not found and no .env.example to copy from. Create .env manually."
  fi
else
  ok ".env already exists."
fi

# Validate required keys are set (not empty, not placeholder)
REQUIRED_VARS=(
  "DATABASE_URL"
  "REDIS_URL"
  "OPENROUTER_API_KEY"
  "OLLAMA_BASE_URL"
  "FRED_API_KEY"
  "TELEGRAM_TOKEN"
  "TELEGRAM_CHAT_ID"
  "HYPERLIQUID_PRIVATE_KEY"
)

log "Validating required environment variables..."
MISSING=()
# shellcheck source=/dev/null
source "${ENV_FILE}"

for var in "${REQUIRED_VARS[@]}"; do
  val="${!var:-}"
  if [ -z "$val" ] || [[ "$val" == *"your"* ]] || [[ "$val" == *"xxx"* ]] || [[ "$val" == *"..."* ]]; then
    MISSING+=("$var")
  fi
done

if [ ${#MISSING[@]} -gt 0 ]; then
  warn "The following variables are missing or still have placeholder values:"
  for v in "${MISSING[@]}"; do echo -e "  ${RED}•${NC} $v"; done
  warn "System will start in SHADOW_MODE until all keys are configured."
else
  ok "All required environment variables are set."
fi

# =============================================================================
# 5. POSTGRESQL
# =============================================================================
log "Checking PostgreSQL connection..."

if command -v psql >/dev/null 2>&1; then
  DB_URL="${DATABASE_URL:-}"
  if [ -n "$DB_URL" ] && [[ "$DB_URL" != *"your"* ]]; then
    if psql "$DB_URL" -c "SELECT 1;" >/dev/null 2>&1; then
      ok "PostgreSQL connection successful."
      log "Running database migrations..."
      if command -v alembic >/dev/null 2>&1; then
        alembic upgrade head && ok "Migrations applied." || warn "Migrations failed — run manually: alembic upgrade head"
      else
        warn "alembic not in PATH — run migrations manually."
      fi
    else
      warn "Could not connect to PostgreSQL at DATABASE_URL. Start DB first."
    fi
  else
    warn "DATABASE_URL not set or is placeholder — skipping DB check."
  fi
else
  warn "psql not available — skipping DB validation."
fi

# =============================================================================
# 6. REDIS
# =============================================================================
log "Checking Redis connection..."

REDIS_URL_VAL="${REDIS_URL:-redis://localhost:6379/0}"
REDIS_HOST=$(echo "$REDIS_URL_VAL" | sed 's|redis://||' | cut -d: -f1)
REDIS_PORT=$(echo "$REDIS_URL_VAL" | sed 's|redis://||' | cut -d: -f2 | cut -d/ -f1)

if command -v redis-cli >/dev/null 2>&1; then
  if redis-cli -h "${REDIS_HOST}" -p "${REDIS_PORT}" ping 2>/dev/null | grep -q "PONG"; then
    ok "Redis connection successful."
  else
    warn "Redis not reachable at ${REDIS_HOST}:${REDIS_PORT}. Start Redis first."
  fi
else
  warn "redis-cli not available — skipping Redis check."
fi

# =============================================================================
# 7. OLLAMA
# =============================================================================
log "Checking Ollama..."

OLLAMA_URL="${OLLAMA_BASE_URL:-http://localhost:11434}"
OLLAMA_MODEL="${OLLAMA_DEFAULT_MODEL:-qwen3:14b}"

if curl -sf "${OLLAMA_URL}/api/tags" >/dev/null 2>&1; then
  ok "Ollama is running at ${OLLAMA_URL}."
  log "Pulling model: ${OLLAMA_MODEL}..."
  if command -v ollama >/dev/null 2>&1; then
    ollama pull "${OLLAMA_MODEL}" && ok "Model ${OLLAMA_MODEL} ready." || warn "Model pull failed — run: ollama pull ${OLLAMA_MODEL}"
  else
    warn "ollama CLI not in PATH — pull model manually."
  fi
else
  warn "Ollama not running at ${OLLAMA_URL}."
  if ! command -v ollama >/dev/null 2>&1; then
    log "Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh && ok "Ollama installed." || fail "Ollama installation failed."
    ollama serve &
    sleep 3
    ollama pull "${OLLAMA_MODEL}" && ok "Model ${OLLAMA_MODEL} ready."
  else
    warn "Start Ollama manually: ollama serve"
  fi
fi

# =============================================================================
# 8. OPENROUTER CHECK
# =============================================================================
log "Checking OpenRouter API key..."

OR_KEY="${OPENROUTER_API_KEY:-}"
OR_URL="${OPENROUTER_BASE_URL:-https://openrouter.ai/api/v1}"

if [ -n "$OR_KEY" ] && [[ "$OR_KEY" != *"sk-or-..."* ]]; then
  STATUS=$(curl -sf -o /dev/null -w "%{http_code}" \
    -H "Authorization: Bearer ${OR_KEY}" \
    "${OR_URL}/models" 2>/dev/null || echo "000")
  if [ "$STATUS" == "200" ]; then
    ok "OpenRouter API key is valid."
  else
    warn "OpenRouter key returned HTTP ${STATUS} — double-check OPENROUTER_API_KEY."
  fi
else
  warn "OPENROUTER_API_KEY not set or is placeholder — skipping validation."
fi

# =============================================================================
# 9. FRED CHECK
# =============================================================================
log "Checking FRED API key..."

FRED_KEY="${FRED_API_KEY:-}"
FRED_URL="${FRED_BASE_URL:-https://api.stlouisfed.org}"

if [ -n "$FRED_KEY" ] && [[ "$FRED_KEY" != *"your"* ]]; then
  STATUS=$(curl -sf -o /dev/null -w "%{http_code}" \
    "${FRED_URL}/fred/series?series_id=GDP&api_key=${FRED_KEY}&file_type=json" 2>/dev/null || echo "000")
  if [ "$STATUS" == "200" ]; then
    ok "FRED API key is valid."
  else
    warn "FRED key returned HTTP ${STATUS} — check FRED_API_KEY."
  fi
else
  warn "FRED_API_KEY not set — skipping validation."
fi

# =============================================================================
# 10. TELEGRAM CHECK
# =============================================================================
log "Checking Telegram bot token..."

TG_TOKEN="${TELEGRAM_TOKEN:-}"
if [ -n "$TG_TOKEN" ] && [[ "$TG_TOKEN" != *"your"* ]]; then
  STATUS=$(curl -sf -o /dev/null -w "%{http_code}" \
    "https://api.telegram.org/bot${TG_TOKEN}/getMe" 2>/dev/null || echo "000")
  if [ "$STATUS" == "200" ]; then
    ok "Telegram bot token is valid."
  else
    warn "Telegram token returned HTTP ${STATUS} — check TELEGRAM_TOKEN."
  fi
else
  warn "TELEGRAM_TOKEN not set — skipping validation."
fi

# =============================================================================
# 11. SHADOW MODE SAFETY CHECK
# =============================================================================
log "Checking safety mode..."

SHADOW="${SHADOW_MODE:-true}"
APP_ENV_VAL="${APP_ENV:-paper}"

if [ "$SHADOW" != "true" ] && [ "$APP_ENV_VAL" == "live" ]; then
  echo ""
  echo -e "${RED}╔══════════════════════════════════════════════════════╗${NC}"
  echo -e "${RED}║  ⚠  LIVE MODE WITH SHADOW_MODE=false DETECTED  ⚠   ║${NC}"
  echo -e "${RED}║  Real orders WILL be executed. Are you sure?         ║${NC}"
  echo -e "${RED}╚══════════════════════════════════════════════════════╝${NC}"
  echo ""
  read -rp "Type 'I UNDERSTAND' to continue: " CONFIRM
  [ "$CONFIRM" == "I UNDERSTAND" ] || fail "Aborted by user. Set APP_ENV=paper or SHADOW_MODE=true to run safely."
else
  ok "System is in safe mode: APP_ENV=${APP_ENV_VAL}, SHADOW_MODE=${SHADOW}."
fi

# =============================================================================
# 12. DIRECTORY STRUCTURE CHECK
# =============================================================================
log "Checking project directory structure..."

REQUIRED_DIRS=(
  "execution" "data" "learning" "telegram" "db"
  "core" "risk" "portfolio" "feedback" "config" "prompts"
)
REQUIRED_FILES=(
  "main.py" "requirements.txt" ".env"
)

for d in "${REQUIRED_DIRS[@]}"; do
  [ -d "$d" ] && ok "Dir: $d" || warn "Missing dir: $d — create it."
done

for f in "${REQUIRED_FILES[@]}"; do
  [ -f "$f" ] && ok "File: $f" || warn "Missing file: $f"
done

# =============================================================================
# DONE
# =============================================================================
echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║           ✅  SETUP COMPLETE                         ║${NC}"
echo -e "${GREEN}╠══════════════════════════════════════════════════════╣${NC}"
echo -e "${GREEN}║  Activate venv:  source ${VENV_DIR}/bin/activate     ║${NC}"
echo -e "${GREEN}║  Run system:     python3 main.py                     ║${NC}"
echo -e "${GREEN}║  Telegram bot:   python3 telegram/bot.py             ║${NC}"
echo -e "${GREEN}║  DB migrations:  alembic upgrade head                ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════╝${NC}"
echo ""
"""

with open("output/requirements.txt", "w") as f:
    f.write(requirements_txt)

with open("output/setup.sh", "w") as f:
    f.write(setup_sh)

print("Files written.")
print(f"requirements.txt: {len(requirements_txt)} chars")
print(f"setup.sh: {len(setup_sh)} chars")
