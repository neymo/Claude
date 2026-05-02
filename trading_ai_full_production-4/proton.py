"""
Proton Wallet
Multi-chain fund routing and long-term storage.
Separate from execution keys — no bot access to withdrawal.
"""
from __future__ import annotations
import logging

logger = logging.getLogger(__name__)


class ProtonWallet:
    """
    Manages fund routing and long-term capital separation.
    Not used for direct execution signing — that is Phantom's role.
    """

    def get_balances(self) -> dict:
        # TODO: query Proton wallet balances
        raise NotImplementedError

    def get_routing_address(self, chain: str) -> str:
        # TODO: return deposit address per chain
        raise NotImplementedError
