# Environment Variables

| Variable | Required | Example | Description |
|---|---|---|---|
| APP_ENV | yes | production | runtime mode |
| DATABASE_URL | yes | postgres://... | PostgreSQL connection |
| REDIS_URL | yes | redis://redis:6379/0 | Redis connection |
| HYPERLIQUID_PRIVATE_KEY | yes | 0x... | Agent wallet key (no withdrawals) |
| HYPERLIQUID_WALLET_ADDRESS | yes | 0x... | Agent wallet address |
| HYPERLIQUID_MAINNET | yes | true | true for mainnet |
| JUPITER_BASE_URL | yes | https://lite.mainnet.jup.ag | Jupiter API endpoint |
| PHANTOM_PRIVATE_KEY | yes | base58... | Phantom wallet signing key |
| PHANTOM_PUBLIC_KEY | yes | base58... | Phantom public key |
| KCEX_API_KEY | yes | key | KCEX API key |
| KCEX_API_SECRET | yes | secret | KCEX API secret |
| KCEX_BASE_URL | yes | https://api.kcex.com | KCEX endpoint |
| BINGX_API_KEY | yes | key | BingX API key |
| BINGX_API_SECRET | yes | secret | BingX API secret |
| BINGX_BASE_URL | yes | https://open-api.bingx.com | BingX endpoint |
| TELEGRAM_BOT_TOKEN | yes | 1234:... | Telegram bot token |
| TELEGRAM_ALLOWED_CHAT_IDS | yes | 12345,67890 | Comma-separated chat IDs |
| OPENROUTER_API_KEY | optional | sk-... | OpenRouter key for cloud agents |
| OPENROUTER_BASE_URL | optional | https://openrouter.ai/api/v1 | OpenRouter endpoint |
| OLLAMA_BASE_URL | optional | http://ollama:11434 | Local model endpoint |
| FRED_API_KEY | optional | key | FRED macro data key |
| MAX_POSITION_SIZE_USD | yes | 10000 | Max per-trade position size |
| MAX_DRAWDOWN_PCT | yes | 0.10 | Max drawdown as decimal |
| SLIPPAGE_THRESHOLD_PCT | yes | 0.005 | Max acceptable slippage |
| CONFIDENCE_THRESHOLD | yes | 0.75 | Min signal confidence for auto |
| SHADOW_MODE | yes | false | Shadow test without live execution |

## Rules
- Never commit secrets.
- Bot keys must not have withdrawal permissions.
- TELEGRAM_ALLOWED_CHAT_IDS strictly enforces who can control the system.
