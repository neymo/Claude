"""
Hyperliquid Connector
Primary perpetual execution via agent wallet. WebSocket + REST.
Docs: https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api
"""
from __future__ import annotations
import logging
import os
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class HyperliquidOrder:
    coin: str
    is_buy: bool
    size: float
    limit_price: float
    order_type: str = "gtc"      # gtc | ioc | alo
    reduce_only: bool = False


@dataclass
class HyperliquidFill:
    order_id: str
    fill_price: float
    fill_size: float
    fee: float
    latency_ms: float


class HyperliquidConnector:
    """
    Agent-wallet based perpetual execution on Hyperliquid.
    Uses WebSocket for low-latency order submission and REST for info queries.
    """

    REST_URL = "https://api.hyperliquid.xyz"
    WS_URL = "wss://api.hyperliquid.xyz/ws"

    def __init__(self):
        self.private_key = os.getenv("HYPERLIQUID_PRIVATE_KEY")
        self.wallet_address = os.getenv("HYPERLIQUID_WALLET_ADDRESS")
        self.mainnet = os.getenv("HYPERLIQUID_MAINNET", "true").lower() == "true"
        self._client = None

    async def connect(self) -> None:
        """Initialize WebSocket connection and authenticate."""
        # TODO: initialize hyperliquid SDK client with WebSocket enabled
        logger.info(f"Hyperliquid connected (mainnet={self.mainnet})")

    async def place_order(self, order: HyperliquidOrder) -> HyperliquidFill:
        """Place order via WebSocket for minimum latency."""
        logger.info(f"Placing order: {order}")
        # TODO: self._client.exchange.place_order(...)
        raise NotImplementedError

    async def cancel_all_orders(self) -> None:
        # TODO: self._client.wsPayloads.cancelAllOrders()
        raise NotImplementedError

    async def get_orderbook(self, coin: str) -> dict:
        # TODO: REST /info for L2 book
        raise NotImplementedError

    async def get_positions(self) -> list:
        # TODO: REST /info for open positions
        raise NotImplementedError

    async def get_account_pnl(self) -> float:
        # TODO: REST /info for account state
        raise NotImplementedError
