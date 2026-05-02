"""
BingX Connector
Backup derivatives execution and large-size liquidity.
Docs: https://bingx-api.github.io/docs/
"""
from __future__ import annotations
import hashlib
import hmac
import logging
import os
import time
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class BingXOrder:
    symbol: str
    side: str           # BUY | SELL
    position_side: str  # LONG | SHORT
    order_type: str     # MARKET | LIMIT
    quantity: float
    price: Optional[float] = None


class BingXConnector:
    """
    USDT-M perpetual futures execution on BingX.
    Used as backup derivatives venue and large-size execution.
    Note: BingX applies order cancellation rate restrictions above threshold.
    """

    def __init__(self):
        self.api_key = os.getenv("BINGX_API_KEY")
        self.api_secret = os.getenv("BINGX_API_SECRET")
        self.base_url = os.getenv("BINGX_BASE_URL", "https://open-api.bingx.com")

    def _sign(self, query_string: str) -> str:
        return hmac.new(self.api_secret.encode(), query_string.encode(), hashlib.sha256).hexdigest()

    async def place_order(self, order: BingXOrder) -> dict:
        # TODO: POST /openApi/swap/v2/trade/order
        raise NotImplementedError

    async def get_orderbook(self, symbol: str, limit: int = 20) -> dict:
        # TODO: GET /openApi/swap/v2/quote/depth
        raise NotImplementedError

    async def get_ticker(self, symbol: str) -> dict:
        # TODO: GET /openApi/swap/v2/quote/ticker
        raise NotImplementedError

    async def get_positions(self) -> list:
        # TODO: GET /openApi/swap/v2/user/positions
        raise NotImplementedError
