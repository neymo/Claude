"""
Risk Manager
Enforces kill switch, drawdown limits, position caps, and slippage thresholds.
"""
from __future__ import annotations
import logging
import os
import redis

logger = logging.getLogger(__name__)

KILL_SWITCH_KEY = "killswitch:global"


class RiskManager:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.max_position_usd = float(os.getenv("MAX_POSITION_SIZE_USD", 10000))
        self.max_drawdown_pct = float(os.getenv("MAX_DRAWDOWN_PCT", 0.10))
        self.slippage_threshold = float(os.getenv("SLIPPAGE_THRESHOLD_PCT", 0.005))

    def is_kill_switch_active(self) -> bool:
        return self.redis.exists(KILL_SWITCH_KEY) > 0

    def activate_kill_switch(self, reason: str = "") -> None:
        self.redis.set(KILL_SWITCH_KEY, 1)
        logger.critical(f"Kill switch activated: {reason}")

    def deactivate_kill_switch(self) -> None:
        self.redis.delete(KILL_SWITCH_KEY)
        logger.info("Kill switch deactivated")

    def pre_trade_check(self, proposal) -> bool:
        if self.is_kill_switch_active():
            logger.warning("Kill switch active — trade blocked")
            return False
        if proposal.size_usd > self.max_position_usd:
            logger.warning(f"Position size {proposal.size_usd} exceeds max {self.max_position_usd}")
            return False
        return True

    def check_drawdown(self, current_drawdown_pct: float) -> bool:
        if current_drawdown_pct >= self.max_drawdown_pct:
            self.activate_kill_switch(f"drawdown={current_drawdown_pct:.2%}")
            return False
        return True

    def check_slippage(self, actual_slippage: float) -> bool:
        return actual_slippage <= self.slippage_threshold
