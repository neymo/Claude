"""
Market State
Unified real-time view of orderbook depth, spreads, latency, and venue scores across all venues.
"""
from __future__ import annotations
import logging
import time
from dataclasses import dataclass, field
from typing import Dict, Optional
import redis

logger = logging.getLogger(__name__)


@dataclass
class VenueState:
    venue: str
    bid: float = 0.0
    ask: float = 0.0
    spread: float = 0.0
    latency_ms: float = 999.0
    liquidity_depth: float = 0.0
    execution_success_rate: float = 1.0
    avg_slippage: float = 0.0
    last_updated: float = field(default_factory=time.time)

    def score(self) -> float:
        return (
            self.liquidity_depth * 0.4
            - self.avg_slippage * 0.3
            - (self.latency_ms / 1000) * 0.2
            + self.execution_success_rate * 0.1
        )


class MarketState:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self._state: Dict[str, VenueState] = {}

    def update_venue(self, venue: str, **kwargs) -> None:
        state = self._state.get(venue, VenueState(venue=venue))
        for k, v in kwargs.items():
            if hasattr(state, k):
                setattr(state, k, v)
        state.last_updated = time.time()
        self._state[venue] = state
        self.redis.set(f"venue:score:{venue}", f"{state.score():.6f}", ex=60)

    def get_venue_score(self, venue: str) -> float:
        cached = self.redis.get(f"venue:score:{venue}")
        if cached:
            return float(cached)
        return self._state.get(venue, VenueState(venue=venue)).score()

    def best_venue_for_pair(self, pair: str) -> Optional[str]:
        if not self._state:
            return None
        return max(self._state.items(), key=lambda x: x[1].score())[0]
