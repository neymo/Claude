"""
Phantom Wallet
Solana wallet used for Jupiter swap signing and Solana asset custody.
"""
from __future__ import annotations
import base58
import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)


class PhantomWallet:
    """
    Signs Solana transactions for Jupiter swap execution.
    Private key is loaded from env only — never logged, never persisted.
    """

    def __init__(self):
        raw = os.getenv("PHANTOM_PRIVATE_KEY", "")
        self.public_key = os.getenv("PHANTOM_PUBLIC_KEY", "")
        self._private_key_bytes = base58.b58decode(raw) if raw else None

    def sign_transaction(self, base64_transaction: str) -> str:
        """
        Sign a base64-encoded Solana transaction.
        Returns signed base64 transaction ready for broadcast.
        """
        if not self._private_key_bytes:
            raise RuntimeError("Phantom private key not set")
        # TODO: use solders or solana-py to decode, sign, and re-encode
        raise NotImplementedError

    def get_public_key(self) -> str:
        return self.public_key
