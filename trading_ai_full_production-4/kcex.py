"""
KCEX Connector
Alt/small-cap liquidity layer and arb leg.
"""
from __future__ import annotations
import hashlib
import hmac
import logging
import os
import time
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class KCEXOrder:
    symbol: str
    side: str     # BUY | SELL
    order_type: str  # LIMIT | MARKET
    quantity: float
    price: Optional[float] = None


class KCEXConnector:
    def __init__(self):
        self.api_key = os.getenv("KCEX_API_KEY")
        self.api_secret = os.getenv("KCEX_API_SECRET")
        self.base_url = os.getenv("KCEX_BASE_URL", "https://api.kcex.com")

    def _sign(self, params: str) -> str:
        return hmac.new(self.api_secret.encode(), params.encode(), hashlib.sha256).hexdigest()

    async def place_order(self, order: KCEXOrder) -> dict:
        # TODO: POST /api/v1/order with signed payload
        raise NotImplementedError

    async def get_orderbook(self, symbol: str) -> dict:
        # TODO: GET /api/v1/depth?symbol=...
        raise NotImplementedError

    async def get_ticker(self, symbol: str) -> dict:
        # TODO: GET /api/v1/ticker/24hr?symbol=...
        raise NotImplementedError
