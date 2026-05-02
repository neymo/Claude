"""
Jupiter Connector
Solana DEX aggregator for best-price spot execution.
Docs: https://dev.jup.ag/docs/
Ultra API: quote → sign (Phantom) → execute
"""
from __future__ import annotations
import logging
import os
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class JupiterQuote:
    input_mint: str
    output_mint: str
    in_amount: str
    out_amount: str
    price_impact_pct: str
    slippage_bps: int
    route_plan: list
    ultra_request_id: Optional[str] = None
    ultra_transaction: Optional[str] = None


@dataclass
class JupiterSwapResult:
    transaction_hash: str
    in_amount: str
    out_amount: str
    price_impact_pct: str


class JupiterConnector:
    """
    Quotes and executes Solana token swaps using Jupiter Ultra API.
    Phantom wallet signs the transaction before submission.
    """

    def __init__(self):
        self.base_url = os.getenv("JUPITER_BASE_URL", "https://lite.mainnet.jup.ag")

    async def get_quote(
        self,
        input_mint: str,
        output_mint: str,
        amount: int,
        slippage_bps: int = 50,
        taker: Optional[str] = None,
    ) -> JupiterQuote:
        """Fetch best-route quote. slippage_bps=50 is 0.5%."""
        # TODO: GET {base_url}/v1/quote?inputMint=...&outputMint=...&amount=...&slippageBps=...&taker=...
        raise NotImplementedError

    async def build_swap_transaction(self, quote: JupiterQuote, wallet_pubkey: str) -> str:
        """Return base64-encoded transaction ready for Phantom signing."""
        # TODO: POST {base_url}/v1/swap with quote payload
        raise NotImplementedError

    async def execute_swap(self, signed_transaction: str, request_id: str) -> JupiterSwapResult:
        """Submit signed transaction to chain via Ultra API execute endpoint."""
        # TODO: POST {base_url}/v1/execute with signed tx and request_id
        raise NotImplementedError
