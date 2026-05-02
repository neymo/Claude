# Exchange Connectors

## Hyperliquid
- Type: Perpetual DEX
- Auth: agent wallet private key (no withdrawal access)
- API: WebSocket + REST
- Endpoint: mainnet / testnet
- Role: primary perp execution

## Jupiter
- Type: Solana DEX aggregator
- Auth: none (quote), Phantom signing (execute)
- API: REST (quote, swap)
- Role: best-price Solana spot execution

## KCEX
- Type: Centralized exchange
- Auth: API key + secret
- Role: alt/small-cap execution, arb leg

## BingX
- Type: Centralized derivatives exchange
- Auth: API key + secret
- Role: backup derivatives, large-size execution, arb leg

## Wallet layer
- Phantom: Solana signing for Jupiter swaps
- Proton: fund routing, long-term storage, capital separation
