"""
Main entry point.
Initializes all services and starts the execution loop.
"""
from __future__ import annotations
import asyncio
import logging
import os
import redis
import psycopg2

from core.execution_router import ExecutionRouter
from core.risk_manager import RiskManager
from core.market_state import MarketState
from connectors.hyperliquid import HyperliquidConnector
from connectors.jupiter import JupiterConnector
from connectors.kcex import KCEXConnector
from connectors.bingx import BingXConnector
from wallets.phantom import PhantomWallet
from wallets.proton import ProtonWallet
from ai.signal_engine import SignalEngine
from ai.reinforcement_model import ReinforcementModel
from ai.arb_engine import ArbEngine
from telegram.bot import build_app
from telegram.handlers import TelegramHandlers

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s — %(message)s")
logger = logging.getLogger(__name__)


async def main() -> None:
    redis_client = redis.from_url(os.environ["REDIS_URL"], decode_responses=True)
    db_conn = psycopg2.connect(os.environ["DATABASE_URL"])

    risk_manager = RiskManager(redis_client)
    market_state = MarketState(redis_client)
    router = ExecutionRouter(market_state, risk_manager)

    hyperliquid = HyperliquidConnector()
    jupiter = JupiterConnector()
    kcex = KCEXConnector()
    bingx = BingXConnector()

    phantom = PhantomWallet()
    proton = ProtonWallet()

    signal_engine = SignalEngine()
    signal_engine.load_models()

    rl_model = ReinforcementModel(db_conn)
    arb_engine = ArbEngine(market_state, redis_client)

    handlers = TelegramHandlers(redis_client, db_conn, risk_manager)
    telegram_app = build_app(handlers)

    await hyperliquid.connect()

    logger.info("Crypto execution system started")

    async with telegram_app:
        await telegram_app.start()
        await telegram_app.updater.start_polling()
        try:
            await asyncio.Event().wait()
        finally:
            await telegram_app.updater.stop()
            await telegram_app.stop()


if __name__ == "__main__":
    asyncio.run(main())
