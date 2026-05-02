"""
Execution Router
Selects optimal venue for each trade based on type, size, chain, and scored venue state.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from enum import Enum
from typing import Optional

from core.market_state import MarketState
from core.risk_manager import RiskManager

logger = logging.getLogger(__name__)


class TradeType(str, Enum):
    PERP = "perp"
    SPOT = "spot"
    FUTURES = "futures"


class Venue(str, Enum):
    HYPERLIQUID = "hyperliquid"
    JUPITER = "jupiter"
    KCEX = "kcex"
    BINGX = "bingx"


@dataclass
class TradeProposal:
    pair: str
    side: str          # BUY | SELL
    trade_type: TradeType
    chain: Optional[str]
    size_usd: float
    entry_price: float
    take_profit: Optional[float]
    stop_loss: Optional[float]
    confidence: float
    reason: str


@dataclass
class RoutingDecision:
    venue: Venue
    fallback_venue: Optional[Venue]
    score: float
    reason: str


class ExecutionRouter:
    """
    Routes trade proposals to the best execution venue.
    Score formula: liquidity_weight - slippage_cost - latency_penalty + execution_success_rate
    """

    SMALL_SIZE_THRESHOLD_USD = 5000

    def __init__(self, market_state: MarketState, risk_manager: RiskManager):
        self.market_state = market_state
        self.risk_manager = risk_manager

    def route(self, proposal: TradeProposal) -> RoutingDecision:
        if not self.risk_manager.pre_trade_check(proposal):
            raise RuntimeError("Risk manager rejected trade proposal")

        venue = self._select_venue(proposal)
        fallback = self._fallback_venue(proposal, venue)
        score = self.market_state.get_venue_score(venue.value)

        logger.info(f"Routing {proposal.pair} → {venue.value} (score={score:.4f})")
        return RoutingDecision(venue=venue, fallback_venue=fallback, score=score,
                               reason=f"Primary: {venue.value}")

    def _select_venue(self, proposal: TradeProposal) -> Venue:
        if proposal.trade_type == TradeType.PERP:
            return Venue.HYPERLIQUID

        if proposal.trade_type == TradeType.SPOT and proposal.chain == "solana":
            return Venue.JUPITER

        if proposal.size_usd < self.SMALL_SIZE_THRESHOLD_USD:
            return Venue.KCEX

        return Venue.BINGX

    def _fallback_venue(self, proposal: TradeProposal, primary: Venue) -> Optional[Venue]:
        if primary == Venue.HYPERLIQUID:
            return Venue.BINGX
        if primary == Venue.JUPITER:
            return Venue.KCEX
        if primary == Venue.KCEX:
            return Venue.BINGX
        return None
